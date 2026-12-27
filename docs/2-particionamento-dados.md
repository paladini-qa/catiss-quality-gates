# Etapa 2 — Particionamento dos dados

**Situação** — Particionamento concluído e verificado. A conferência visual do PDF acadêmico permanece pendente.

Branch `2-particionamento-dados` · [§ 3.2.2, pp. 27–28](tcc.md#sec-3-2-2) · [R02](requisitos.md) · [Metodologia](metodologia.md)

## Objetivo

Separar piloto, referência, calibração, validação e auditoria a partir da base consolidada.

## Resultados

As cinco partições cobrem os 80.084 registros da base consolidada. Os dez pares de conjuntos tiveram interseção vazia tanto por ID quanto por texto. O [relatório de particionamento](../results/etapa-2/particionamento.json) contém as assinaturas SHA-256 da base e dos manifestos, as versões do ambiente, a distribuição conjunta por classe e período e os resultados por par.

| Manifesto | Bug | Melhoria | Dúvida | Antes de 2021 | Em 2021 | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `piloto.csv` | 2.005 | 1.652 | 347 | 1.019 | 2.985 | 4.004 |
| `referencia.csv` | 5.014 | 4.130 | 867 | 2.547 | 7.464 | 10.011 |
| `calibracao.csv` | 5.013 | 4.129 | 868 | 2.548 | 7.462 | 10.010 |
| `validacao.csv` | 12.033 | 9.910 | 2.082 | 6.112 | 17.913 | 24.025 |
| `auditoria.csv` | 16.044 | 13.215 | 2.775 | 8.151 | 23.883 | 32.034 |
| **Total** | **40.109** | **33.036** | **6.939** | **20.377** | **59.707** | **80.084** |

**Limitação.** Validação e auditoria compartilham 5.845 repositórios. Os critérios do TCC separam os registros por ID e texto, sem exigir exclusividade de repositório ou URL de issue. O resultado não permite concluir que o classificador generaliza para repositórios inéditos. A [sobreposição com o treino bruto](1-preparacao-base-dados.md) continua sendo uma limitação distinta.

## Como reproduzir

Na raiz do projeto, use o ambiente Python 3.15.2 da [etapa 1](1-preparacao-base-dados.md). Atualize as dependências e execute os comandos abaixo no PowerShell. Se já houver uma base consolidada com a assinatura correta, a preparação pode ser omitida.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m catiss.prepare
.\.venv\Scripts\python.exe -m catiss.partition
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

A [rotina](../catiss/partition.py) verifica o SHA-256 da base contra o relatório versionado da etapa 1. Gera os cinco manifestos e `particionamento.json` em `artifacts/etapa-2/`, fora do Git. Cada linha contém `id`, `source_record`, `labels` e `period`. Recupere o texto pelo campo `id` em `artifacts/etapa-1/base.csv`, conferindo a relação um para um. Somente `text` deve ser fornecido ao classificador.

### Convenções de implementação

1. Calcular os tamanhos inteiros das três partições gerais (30%, 30%, 40%). Dentro da primeira, dividir os 24.025 registros na proporção 2:5:5, equivalente a 5%, 12,5% e 12,5% da base. Distribuir as sobras pelos maiores restos em cada nível. O empate entre referência e calibração favorece referência pela ordem da § 3.2.2.
2. Ordenar a entrada por ID e usar `train_test_split` do Scikit-learn com `random_state=42` em cada divisão. Estratificar conjuntamente por classe e período. Separar auditoria e depois validação. No grupo restante, separar piloto e depois calibração. Os demais registros compõem a referência.
3. Ordenar os manifestos por ID e gravá-los em UTF-8 com quebras LF. Manter a semente e o procedimento fixos para as próximas etapas.

## Histórico de trabalho

### 2026-12-27 — Inspeção e convenções de reprodução

Conferi o SHA-256 de `artifacts/etapa-1/base.csv` com o [relatório de limpeza](../results/etapa-1/limpeza.json). Os 80.084 registros formam seis estratos de classe e período. Antes de sortear os registros, defini o arredondamento pelos maiores restos em dois níveis, com desempate pela ordem de apresentação na § 3.2.2. As proporções, a semente e as duas faixas temporais seguem o TCC. O próximo passo é gerar os manifestos e verificar cobertura e interseções.

### 2026-12-27 — Geração, conferência e atualização acadêmica

Implementei o particionamento e os [testes da etapa](../tests/test_partition.py). Os 14 testes das etapas 1 e 2 passaram. A segunda execução reproduziu as cinco assinaturas. A leitura independente dos manifestos confirmou a correspondência com a base, a presença de cada registro uma só vez e as contagens da tabela.

Conferi a capacidade para o piloto, a calibração, os lotes operacionais e as cinco réplicas por condição de S0 a S5, sem sortear lotes. Por exemplo, em S3 as cinco réplicas de auditoria demandam 3.005 bugs anteriores a 2021 pelas proporções da referência. Há 3.507 disponíveis. A capacidade de execução em CPU ainda depende do piloto.

O [commit acadêmico fe8ea8d](https://github.com/paladini-qa/tcc-vitor-paladini/commit/fe8ea8d9ed0a572a6c505b2df04f7d2231174889) registra a tabela no capítulo 4 e a limitação de generalização no capítulo 5. Conferi os números, os dez pares de repositórios, as referências LaTeX e a integridade dos capítulos 1 a 3 contra `9cd9c1d`. O TeX Live 2021 está indisponível para compilar o PDF. Na [etapa 3](3-preparacao-otimizacao-catiss.md), conferir o artefato e a assinatura de `piloto.csv` antes de selecionar o lote de inferência.

[Índice das etapas](../README.md#etapas) · [Orientações de registro](../AGENTS.md#registro)
