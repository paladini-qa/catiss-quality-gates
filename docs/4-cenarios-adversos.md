# Etapa 4 — Indução de cenários adversos

**Situação** — Indução concluída e verificada. Os 30 pares estão prontos. A compilação e a revisão visual do PDF acadêmico permanecem pendentes.

Branch `4-cenarios-adversos` · [§ 3.2.4, pp. 29–31](tcc.md#sec-3-2-4) · [R04](requisitos.md) · [Cenários experimentais](cenarios-experimentais.md)

## Resultado da geração

A [rotina de montagem](../catiss/scenarios.py) gerou cinco pares por cenário. Cada par tem 600 registros de validação e 1.200 de auditoria. A tabela mostra contagens por lote. Em S0, o intervalo corresponde ao menor e ao maior número de bugs entre as cinco réplicas.

| Cenário | Contagem observada | Validação | Auditoria |
| --- | --- | ---: | ---: |
| S0 | Bugs no controle | 289 a 322 | 555 a 623 |
| S1 | Registros alterados | 120 | 240 |
| S2 | Registros anteriores a 2021 | 300 | 600 |
| S3 | Registros anteriores a 2021 | 600 | 1.200 |
| S4 | Bugs | 450 | 900 |
| S5 | Bugs | 540 | 1.080 |

O [índice dos 60 lotes](../results/etapa-4/lotes.csv) contém as sementes, as classes de origem antes da indução, os períodos, as quantidades de falhas e os hashes dos lotes e manifestos. O [relatório](../results/etapa-4/cenarios.json) registra as assinaturas dos insumos, a capacidade e as interseções entre cenários. Nas chaves de capacidade, o primeiro componente é a classe, o segundo é o período e `*` indica uma dimensão sem cota. A etapa ainda não mede o desempenho do classificador nem a adequação dos lotes.

## Dificuldades e limites

- **Distinguir texto ausente de vazio.** Em S1, a leitura tabular poderia converter os dois casos em um mesmo valor ausente. Cada linha JSON mantém a presença ou a ausência da chave. Houve 200 casos de cada tipo de falha na validação e 400 de cada tipo na auditoria. A conferência individual encontrou 1.800 registros alterados, cada um com uma única falha.
- **Preservar as classes em grupos de tamanhos diferentes.** Em S2, cada metade da auditoria contém 300 bugs, 248 melhorias e 52 dúvidas. Em S3, o arredondamento sobre os 1.200 registros produziu 601, 495 e 104. Essa diferença de uma unidade entre as composições totais decorre dos maiores restos, aplicados por grupo temporal. Todos os estratos comportaram cinco réplicas.
- **Separar réplicas e medir a reutilização.** Não houve repetição dentro de um lote nem entre réplicas da mesma condição na mesma partição. A validação reuniu 18.000 ocorrências de 12.970 IDs distintos e a auditoria, 36.000 de 22.263. Desses IDs, 4.115 e 9.958, respectivamente, aparecem em mais de uma condição. A maior interseção ocorreu entre S2 e S3, com 741 IDs na validação e 2.246 na auditoria. Essa dependência limita a comparação entre cenários. Nenhum ID ou texto de origem foi compartilhado entre validação e auditoria.

## Reprodução e uso

Use a base, os manifestos e o ambiente da [etapa 2](2-particionamento-dados.md). Execute a partir da raiz, com Python 3.15.2 e NumPy 2.5.5.

```powershell
.\.venv\Scripts\python.exe -m catiss.scenarios
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

A saída padrão é `artifacts/etapa-4/`. Para repetir sem substituir os lotes existentes, indique um diretório novo, por exemplo `python -m catiss.scenarios artifacts/reproducao-4`. O teste de integração refaz a geração em diretório temporário e compara o índice com a versão registrada. Os hashes consideram os arquivos gerados em UTF-8 com quebras LF.

O gerador ordena os registros por ID e usa NumPy PCG64 com uma semente por lote. A cada réplica, permuta os registros ainda disponíveis em cada estrato e retira a cota necessária. Em seguida, embaralha o lote. Em S1, uma nova permutação das posições do lote define três grupos disjuntos para texto vazio, campo ausente e rótulo inválido. A população disponível é reiniciada ao mudar de cenário.

Para o par S1, réplica 2, por exemplo, os arquivos são `validacao/s1-r2.jsonl` e `auditoria/s1-r2.jsonl`. Cada linha contém `id`, `text` e `labels`, ressalvadas as falhas induzidas. Em `manifestos/`, a mesma estrutura com extensão `.json` guarda os IDs em ordem, a semente e as transformações com linha contada a partir de 1. Os manifestos permitem a conferência independente das falhas. Mantenha-os separados da entrada dos gates. Preserve o mesmo candidato para A–E e o par de auditoria fixo. Somente o texto deve chegar ao classificador.

## Histórico de trabalho

### 2027-01-02 — Conferência dos insumos

Conferi os hashes da base e dos manifestos de referência, validação e auditoria com o [relatório da etapa 2](../results/etapa-2/particionamento.json). Para preservar as proporções globais da referência em S2 e S3, usei os pesos 5.014, 4.130 e 867 na ordem dos códigos das classes. Em S3, as cinco réplicas de auditoria exigem 3.005 dos 3.507 bugs anteriores a 2021. A geração deve verificar todos os estratos antes do sorteio.

Fixei as convenções de reprodução antes de selecionar os registros. Para o cenário de índice `s` entre 0 e 5 e a réplica `r` entre 1 e 5, a semente é `base + 5*s + r - 1`, com bases 100 e 200 previstas no TCC. O desempate de maiores restos segue a ordem dos códigos 0, 1 e 2. Para S1, escolhi registros individuais em JSON Lines para distinguir a ausência de `text` da cadeia vazia. O inteiro `-1` representa um rótulo fora do domínio.

### 2027-01-02 — Geração, verificação e redação do TCC

Gerei os lotes e seus manifestos em `artifacts/etapa-4/`, fora do Git. Os 27 testes passaram. Os [testes da etapa](../tests/test_scenarios.py) incluíram capacidade insuficiente, desempate de cotas, rejeição de insumo alterado e comparação de cada linha com a base. A segunda geração reproduziu os 60 lotes e os 60 manifestos. Conferi também os hashes dos arquivos locais contra o índice versionado e as contagens das falhas por tipo.

O [commit acadêmico c03313b](https://github.com/paladini-qa/tcc-vitor-paladini/commit/c03313b44e2bcacafb430721b8e1b87c8bdf3e14) acrescentou a tabela e as dificuldades de montagem ao capítulo 4 e discutiu a dependência entre cenários no capítulo 5. Verifiquei os números, as inclusões, as referências e a estrutura LaTeX. Os capítulos 1 a 3 permanecem idênticos a `9cd9c1d`. O TeX Live 2021 não está instalado. A [etapa 5](5-pipelines.md) aguarda solicitação de início.

[Índice das etapas](../README.md#etapas) · [Orientações de registro](../AGENTS.md#registro)
