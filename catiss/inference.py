"""Inferência em CPU com o CatIss salvo. O modelo recebe apenas IDs e máscaras."""

import json
import sys
import time
from pathlib import Path

import numpy as np

MODEL = Path("model")
THREADS = 6
BATCH = 100
LENGTH = 200
FILES = {
    "pytorch-fp32": "pytorch_model.bin",
    "onnx-fp32": "catiss.onnx",
    "onnx-int8": "catiss-int8.onnx",
}


def encode(texts):
    from tokenizers import Tokenizer

    tokenizer = Tokenizer.from_file(str(MODEL / "tokenizer.json"))
    tokenizer.enable_truncation(max_length=LENGTH, direction="right")
    tokenizer.enable_padding(length=LENGTH, pad_token="<pad>", pad_id=1)
    encoded = tokenizer.encode_batch(list(texts))
    return {
        "input_ids": np.array([t.ids for t in encoded], dtype=np.int64),
        "attention_mask": np.array([t.attention_mask for t in encoded], dtype=np.int64),
    }


def load_original(path):
    import torch
    from transformers import RobertaConfig, RobertaForSequenceClassification

    torch.set_num_threads(THREADS)
    torch.set_num_interop_threads(1)
    config = RobertaConfig.from_json_file(str(MODEL / "config.json"))
    config._attn_implementation = "eager"
    model = RobertaForSequenceClassification(config)
    state = torch.load(path, map_location="cpu", weights_only=True)
    # Versões antigas também salvavam o buffer determinístico das posições.
    positions = state.pop("roberta.embeddings.position_ids", None)
    if positions is not None and not torch.equal(positions, model.roberta.embeddings.position_ids):
        raise ValueError("Posições incompatíveis com a configuração")
    if any(t.is_floating_point() and t.dtype != torch.float32 for t in state.values()):
        raise ValueError("Os pesos recebidos não estão em FP32")
    model.load_state_dict(state, strict=True)
    return model.eval()


def export(root):
    import torch

    class Logits(torch.nn.Module):
        def __init__(self):
            super().__init__()
            self.classifier = load_original(root / FILES["pytorch-fp32"])

        def forward(self, input_ids, attention_mask):
            return self.classifier(input_ids=input_ids, attention_mask=attention_mask).logits

    inputs = torch.zeros((1, LENGTH), dtype=torch.long)
    torch.onnx.export(
        Logits().eval(), (inputs, torch.ones_like(inputs)), root / FILES["onnx-fp32"],
        input_names=["input_ids", "attention_mask"], output_names=["logits"],
        dynamic_axes={key: {0: "batch"} for key in ("input_ids", "attention_mask", "logits")},
        opset_version=17, dynamo=False,
    )


def quantize(root):
    import onnx
    from onnxruntime.quantization import QuantType, quantize_dynamic

    target = root / FILES["onnx-int8"]
    quantize_dynamic(
        root / FILES["onnx-fp32"], target, weight_type=QuantType.QInt8,
        op_types_to_quantize=["MatMul", "Gemm"],
    )
    graph = onnx.load(target)
    onnx.checker.check_model(graph)
    if not any(node.op_type == "MatMulInteger" for node in graph.graph.node):
        raise ValueError("Nenhuma multiplicação quantizada")


def predictor(name, path):
    if name == "pytorch-fp32":
        import torch

        model = load_original(path)

        @torch.inference_mode()
        def forward(inputs):
            tensors = {key: torch.from_numpy(value) for key, value in inputs.items()}
            return model(**tensors).logits.numpy()

        return forward

    import onnxruntime as ort

    options = ort.SessionOptions()
    options.intra_op_num_threads = THREADS
    options.inter_op_num_threads = 1
    session = ort.InferenceSession(str(path), options, providers=["CPUExecutionProvider"])
    return lambda inputs: session.run(["logits"], inputs)[0]


def predict(forward, inputs):
    if set(inputs) != {"input_ids", "attention_mask"}:
        raise ValueError("Entradas inesperadas")
    size = len(inputs["input_ids"])
    if not size or any(v.shape != (size, LENGTH) for v in inputs.values()):
        raise ValueError("Dimensões incompatíveis")
    predictions = []
    for i in range(0, size, BATCH):
        batch = {key: value[i:i+BATCH] for key, value in inputs.items()}
        logits = forward(batch)
        if logits.shape != (min(BATCH, size - i), 3) or not np.isfinite(logits).all():
            raise ValueError("Saída inválida do CatIss")
        predictions.extend(logits.argmax(axis=1).tolist())
    return predictions


def measure(name, root):
    import psutil

    with np.load(root / "entradas.npz", allow_pickle=False) as data:
        inputs = dict(data)
    forward = predictor(name, root / FILES[name])
    start = time.perf_counter_ns()
    predictions = predict(forward, inputs)
    elapsed = time.perf_counter_ns() - start
    if sys.platform == "win32":
        peak = psutil.Process().memory_info().peak_wset
    else:
        import resource

        peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        if sys.platform != "darwin":
            peak *= 1024
    return {"duracao_ns": elapsed, "pico_bytes": peak, "predicoes": predictions}


if __name__ == "__main__":
    action, directory = sys.argv[1:]
    if action == "export":
        export(Path(directory))
    elif action == "quantize":
        quantize(Path(directory))
    else:
        print(json.dumps(measure(action, Path(directory))))
