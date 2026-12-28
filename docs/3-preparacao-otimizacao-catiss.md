# Etapa 3 — Preparação e otimização do modelo CatIss

**Situação** — Piloto concluído. CatIss original em PyTorch FP32 congelado. A conferência visual do PDF acadêmico permanece pendente.

Branch `3-preparacao-otimizacao-catiss` · [§ 3.2.3, pp. 28–29](tcc.md#sec-3-2-3) · [R03](requisitos.md) · [Metodologia](metodologia.md)

## Resultado do piloto

O **PyTorch FP32** teve a menor mediana de duração entre as alternativas elegíveis. O ONNX FP32 reproduziu todas as predições do original com menor pico de memória, mas a duração decidiu a seleção antes do desempate. O ONNX INT8 foi mais rápido, porém perdeu 0,01021 de Macro-F1 e 0,02834 de revocação em melhorias. Cada perda isoladamente supera a tolerância de 0,01 da § 3.2.3.

| Implementação | Mediana (s) | Maior pico (MiB) | Macro-F1 | Rev. bug | Rev. melhoria | Rev. dúvida |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PyTorch FP32 | 104,37 | 3436,2 | 0,8159 | 0,9003 | 0,8745 | 0,5962 |
| ONNX FP32 | 105,78 | 2141,7 | 0,8159 | 0,9003 | 0,8745 | 0,5962 |
| ONNX INT8 | 58,30 | 1734,5 | 0,8057 | 0,9003 | 0,8462 | 0,6346 |

O [relatório do piloto](../results/etapa-3/piloto.json) reúne as nove medições, matrizes de confusão, assinaturas e versões. As predições de cada implementação se repetiram nas três rodadas. A amostra é única. Esses números descrevem o piloto local e não estimam o custo dos gates no GitHub Actions.

### Artefato para as próximas etapas

Use `artifacts/etapa-3/pytorch_model.bin` com o SHA-256 em `congelado.sha256` do relatório e as versões de configuração e tokenização indicadas em `fontes_sha256`. Preserve os [parâmetros de inferência](../catiss/inference.py) e as [dependências](../requirements-piloto.txt). Verifique os hashes antes do baseline. Não refaça a seleção na referência, na calibração, nas configurações A–E ou na auditoria.

## Como reproduzir

Gere a base e o manifesto `piloto.csv` conforme a [etapa 2](2-particionamento-dados.md). Salve [pytorch_model.bin](https://drive.google.com/file/d/16_Ecg4oDSnO6Guiucc4NhgEk1A_xaRtP/view) em um diretório novo, por exemplo `artifacts/reproducao-3/`. O arquivo vem da [pasta indicada pelos autores](../model/README.md). Confira a assinatura antes da exportação.

```powershell
py -3.13 -m venv artifacts/piloto-venv
$python = ".\artifacts\piloto-venv\Scripts\python.exe"
& $python -m pip install -r requirements-piloto.txt
& $python -m pip check
& $python -m catiss.benchmark artifacts/reproducao-3
& $python -m unittest discover -s tests -v
```

O [executor](../catiss/benchmark.py) grava os arquivos no diretório informado. Uma reprodução não substitui o registro da seleção. Conserve os binários, as entradas, `lote.csv`, as predições por repetição e os relatórios locais fora do Git. Os hashes dos fontes textuais usam quebras de linha LF. Os hashes dos artefatos gerados usam os bytes dos arquivos.

## Como foram feitas as medições

1. A [amostragem](../catiss/pilot.py) verifica as assinaturas da etapa 2 e ordena o manifesto do piloto por ID. Usa a saída de teste de `train_test_split` com os estratos de classe e período. Recupera os textos pela combinação de ID, registro de origem e classe. A ordem do sorteio permanece fixa.
2. A [inferência](../catiss/inference.py) usa o tokenizador local, com tokens especiais, truncamento e preenchimento à direita. O arquivo de entrada contém apenas IDs de tokens e máscaras de atenção. A implementação original usa a arquitetura RoBERTa em modo de avaliação e exige correspondência integral dos pesos. A exportação usa ONNX opset 17. A quantização dinâmica usa pesos INT8 nas operações compatíveis de multiplicação de matrizes.
3. Cada medição inicia um processo em CPU. O cronômetro começa após a leitura das entradas e a carga do modelo. Inclui os seis lotes, a verificação dos logits e a escolha da classe de maior escore. Não há aquecimento separado. O pico de memória corresponde ao máximo do conjunto de trabalho do processo no Windows até o fim da inferência, incluindo carga e inicialização.
4. O processo principal compara as predições com os rótulos. Nas matrizes, as linhas representam classes reais e as colunas, preditas, na ordem bug, melhoria e dúvida. A [seleção](metodologia.md) compara as frações antes do arredondamento. Uma execução incompleta ou com predições instáveis exige investigação antes de congelar o artefato.

## Histórico de trabalho

### 2026-12-27 — Preparação do piloto

Conferi as assinaturas da base e do piloto com o [relatório da etapa 2](../results/etapa-2/particionamento.json). Localizei os pesos na [pasta indicada pelo CatIss](../model/README.md). O ONNX Runtime não estava disponível para o Python 3.15 do projeto. Separei o ambiente do piloto para preservar as etapas anteriores.

Antes das medições, mantive a semente 42 e os estratos conjuntos da etapa 2. Adotei o limite de 200 tokens e o lote de 100 do [modelo salvo](../model/model_args.json), seis threads de cálculo para os seis núcleos físicos e rotação à esquerda a partir de PyTorch, ONNX FP32 e ONNX INT8. Para o desempate por memória, defini o maior pico entre as três execuções de cada implementação. São escolhas de execução para reproduzir o ensaio.

### 2026-12-27 — Validação dos insumos

O arquivo baixado tem 498.678.125 bytes. O SHA-256 `e362c324de13d04dfe002371a391a20453b6ec490a65d3364910a6d23fea3d6e` confere com o metadado do Drive. Os 20 testes iniciais passaram, incluindo isolamento da amostra, rotação, ausência de rótulos na entrada do modelo, perda de exatamente 0,01 e desempates. A amostra contém 301 bugs, 247 melhorias e 52 dúvidas. Desses 600 registros, 153 são anteriores a 2021.

### 2026-12-27 — Execução, seleção e atualização acadêmica

Executei `python -m catiss.benchmark` no ambiente isolado com Python 3.13.17, Windows 11 e AMD Ryzen 5 5600G. O verificador de dependências passou. O PyTorch 2.8.0 carregou os pesos sem treinamento. A exportação utilizou o exportador TorchScript legado. O ONNX Runtime recomendou pré-processar o grafo antes da quantização. A validação do grafo INT8 confirmou multiplicações quantizadas e as três alternativas completaram as repetições. Nenhum dado de referência, calibração, validação ou auditoria participou da seleção.

Mantive os códigos originais 0, 1 e 2. A matriz do PyTorch teve 271, 216 e 31 acertos, respectivamente. Em cada linha a classe mais predita coincide com a classe real. Essa verificação empírica complementa a [conferência da base](1-preparacao-base-dados.md). A configuração dos pesos ainda usa nomes genéricos.

Os 22 testes das três etapas passaram. Os [testes do piloto](../tests/test_pilot.py) reproduziram o lote, conferiram os arquivos e as predições locais, recalcularam as métricas com scikit-learn e reproduziram a seleção a partir das matrizes. O [commit acadêmico 9beb944](https://github.com/paladini-qa/tcc-vitor-paladini/commit/9beb94480ef351d39a1fa0af98cd821d2971e558) contém a tabela no capítulo 4 e a limitação no capítulo 5. Conferi os números, as referências LaTeX e a integridade dos capítulos 1 a 3 em relação a `9cd9c1d`. O TeX Live 2021 está indisponível para compilar o PDF. A [etapa 4](4-cenarios-adversos.md) aguarda autorização de início.

[Índice das etapas](../README.md#etapas) · [Orientações de registro](../AGENTS.md#registro)
