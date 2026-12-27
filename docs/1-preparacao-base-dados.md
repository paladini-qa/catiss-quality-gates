# Etapa 1 — Preparação da base de dados e extração

**Situação** — Preparação concluída. Há sobreposição de URLs com o treino bruto. A validação visual da redação em LaTeX permanece pendente.

Branch `1-preparacao-base-dados` · [§ 3.2.1, pp. 26–27](tcc.md#sec-3-2-1) · [R01](requisitos.md) · [Metodologia](metodologia.md)

## Objetivo

Consolidar os registros do CatIss sem alterar o texto fornecido ao modelo.

## Resultados da preparação

O [relatório de limpeza](../results/etapa-1/limpeza.json) registra contagens, versões e assinaturas SHA-256. A [conferência da origem](../results/etapa-1/origem.json) registra os dados usados para verificar a codificação e a interseção com o treino.

| Classe | Código | Entrada | Consolidada |
| --- | --- | ---: | ---: |
| Bug | 0 | 40.288 | 40.109 |
| Melhoria (enhancement) | 1 | 33.203 | 33.036 |
| Dúvida (question) | 2 | 7.027 | 6.939 |
| **Total** | | **80.518** | **80.084** |

A base final contém 37.753 repositórios e 59.707 registros de 2021. Não foram encontrados campos ausentes, textos vazios ou rótulos inválidos. Todos os totais de limpeza previstos na § 3.2.1 foram reproduzidos.

**Limitação de origem.** Dos 80.084 registros, 5.474 correspondem a 5.403 URLs de issues que também aparecem nos 722.899 registros do treino bruto. A comparação usa igualdade de `issue_url`. A mesma URL pode ocorrer em mais de um registro. A interseção não demonstra quais exemplos foram usados no ajuste dos pesos. A limpeza preservou esses registros de acordo com o protocolo. Considerar essa limitação na avaliação preditiva.

## Como reproduzir

Na raiz do repositório, use Python 3.15.2 e os comandos abaixo no PowerShell. A preparação e os testes usam o [CSV versionado](../data/test_clean_concat_200.csv) e dispensam os arquivos externos.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m catiss.prepare
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

A [rotina de preparação](../catiss/prepare.py) grava as saídas em `artifacts/etapa-1/`. A pasta é local e pode ser regenerada. Os relatórios da execução documentada ficam em [results/etapa-1/](../results/etapa-1/).

| Arquivo | Uso |
| --- | --- |
| `base.csv` | Entrada para a etapa 2. Preserva `text` e `labels` e acrescenta `source_record`, `id`, `created_at`, `year` e `repository` |
| `exclusoes.csv` | Posição original, código de classe e motivo de cada exclusão |
| `limpeza.json` | Verificações, contagens por classe e ano e assinaturas da entrada e das saídas |
| `origem.json` | Resultado da conferência adicional com os arquivos brutos |

`source_record` conta registros de dados a partir de 1, sem o cabeçalho. O identificador `id` é o SHA-256 do texto exato em UTF-8 e independe da ordem das linhas. A rotina mantém a primeira ocorrência de cada par após a exclusão integral dos grupos conflitantes. Se encontrar dados inválidos ou metadados ilegíveis, interrompe a execução para investigação. Essas são escolhas de implementação para preservar a rastreabilidade.

O CSV veio do commit `ed7932d` do CatIss. O Git registra o arquivo com quebras LF, enquanto a cópia usada nesta execução tinha CRLF. O SHA-256 da entrada depende dessas quebras. Os arquivos gerados usam LF e os testes verificam suas assinaturas contra o relatório versionado.

### Conferência adicional de origem

Para repetir a [verificação de proveniência](../catiss/provenance.py), baixe os dois arquivos públicos indicados pelo [projeto CatIss](../data/README.md). Mantenha os arquivos compactados. O download total é de aproximadamente 277 MB.

```powershell
New-Item -ItemType Directory -Force -Path artifacts/originais
foreach ($split in 'test', 'train') {
    $name = "github-labels-top3-803k-$split.tar.gz"
    curl.exe --fail --location --output "artifacts/originais/$name" "https://tickettagger.blob.core.windows.net/datasets/$name"
    if ($LASTEXITCODE) { throw "Falha ao baixar $name" }
}
.\.venv\Scripts\python.exe -m catiss.provenance
```

A correspondência segue a ordem de teste preservada no [notebook original](../notebooks/data_preprocess.ipynb). A rotina verifica o número de registros, a data, a associação do autor, o repositório e o par rótulo/código em cada posição. Depois recupera as URLs das posições mantidas e as compara com o treino bruto. Não há inferência nem treinamento nesta etapa.

## Histórico de trabalho

### 2026-12-27 — Inspeção da base original

Criei o ambiente virtual e fixei as dependências em [requirements.txt](../requirements.txt). A leitura independente do CSV com a biblioteca padrão do Python confirmou 80.518 registros, 37.817 repositórios e anos de 2007 a 2021. Os 137 textos conflitantes ocupam 280 registros e abrangem cinco das 159 duplicatas excedentes. Após retirar esses grupos, restam 154 duplicatas excedentes. O cálculo exploratório reproduziu as três contagens previstas no TCC. A etapa seguinte desta verificação é confrontar os rótulos e a origem da base com os arquivos indicados pelo CatIss.

### 2026-12-27 — Consolidação, conferência e redação

Implementei a preparação e a conferência de origem, gerei os arquivos acima e validei os códigos nas 80.518 linhas. Uma segunda leitura independente confirmou a interseção por URL. O [modelo local](../model/config.json) usa nomes genéricos. A correspondência com as saídas do artefato de inferência ainda precisa ser conferida no piloto.

Os [sete testes](../tests/test_preparation.py) passaram, incluindo preservação de cada texto e rótulo, rastreamento das 434 exclusões, IDs estáveis, conflitos, entradas inválidas e sobreposição simulada. A repetição da preparação e da conferência gerou relatórios idênticos. O CSV original permaneceu intacto.

Atualizei somente a § 3.2.1 do repositório acadêmico no commit `f851589`. Conferi a inclusão do capítulo, a chave de citação, as chaves LaTeX e os números contra os relatórios. O TeX Live 2021 estava indisponível para recompilar e conferir a paginação. A [etapa 2](2-particionamento-dados.md) começa pela conferência da assinatura de `base.csv` antes da divisão dos dados.

### 2026-12-27 — Correção da redação e fluxo de branches

O commit acadêmico `25e2913` corrigiu a edição anterior de `f851589`. A seção 3.2.1 voltou ao texto original. O capítulo 4 apresenta a limpeza, a distribuição por classe e a interseção das URLs. O capítulo 5 discute a limitação para a análise de desempenho em issues inéditas. A comparação com `9cd9c1d` confirmou que os capítulos 1 a 3 são idênticos. Verifiquei a ordem dos cinco capítulos, referências, totais e percentuais. A compilação com TeX Live 2021 permanece pendente.

Por orientação do autor, as próximas atualizações do texto acadêmico ficam restritas aos capítulos 4 e 5. O [AGENTS.md](../AGENTS.md) registra essa regra e o uso de branches encadeadas com o mesmo nome nos dois repositórios. A próxima branch é `2-particionamento-dados`.

[Índice das etapas](../README.md#etapas) · [Orientações de registro](../AGENTS.md#registro)
