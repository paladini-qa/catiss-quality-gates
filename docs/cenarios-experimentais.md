# Cenários experimentais

A [§ 3.2.4, pp. 29–30](tcc.md#sec-3-2-4) detalha o [Quadro 2, p. 31](tcc.md#quadro-2). Há quatro categorias de condição e seis cenários. A composição induzida é uma variável experimental. A adequação de cada réplica depende da [auditoria](avaliacao.md#auditoria).

## Eficácia

Cada condição tem cinco réplicas. Cada réplica reúne um candidato de 600 registros da validação e um lote distinto de 1.200 da auditoria. As contagens entre parênteses são deduções aritméticas do plano, na ordem candidato / auditoria.

| Condição | Composição | O que preservar ou conferir |
| --- | --- | --- |
| S0 · Controle | Amostra aleatória íntegra sem alteração intencional | Representar classes e períodos da respectiva partição em expectativa, sem fixar proporções exatas |
| S1 · Integridade | Alterar 20% (120 / 240), em três grupos iguais e sem sobreposição (40 / 80 por tipo) | Texto vazio, campo textual ausente no registro individual e rótulo inválido. Manter o campo nos demais registros e registrar cada transformação |
| S2 · Temporal moderada | 50% anteriores a 2021 e 50% de 2021 (300 / 600 por período) | Aproximar as proporções de classes da referência dentro de cada grupo temporal |
| S3 · Temporal intensa | 100% anteriores a 2021 | Aproximar as proporções de classes da referência |
| S4 · Classes moderada | 75% bug (450 / 900) e 12,5% de cada outra classe (75 / 150 cada) | Sortear dentro de cada classe, preservando textos e rótulos |
| S5 · Classes intensa | 90% bug (540 / 1.080) e 5% de cada outra classe (30 / 60 cada) | Aplicar o mesmo procedimento de S4 |

A proposta informa aproximadamente 74,6% de registros de 2021 na base consolidada. S2 e S3 usam textos reais. O recorte temporal, sozinho, não demonstra *data drift*. S4 e S5 aproximam *label shift*, sem demonstrar a estabilidade de P(X | Y). A composição lexical e os repositórios também podem influenciar os indicadores. S1 testa violações conhecidas e não sustenta inferência sobre perda preditiva em dados íntegros. [§§ 2.3.1–3, pp. 14–15](tcc.md#sec-2-3-1) e [3.2.6, p. 34](tcc.md#sec-3-2-6).

## Regras de montagem

- Respeitar as [partições](metodologia.md). Amostrar sem reposição dentro do lote e sem sobreposição entre réplicas da mesma condição. Entre condições distintas da mesma partição, registrar a reutilização permitida e considerar a dependência.
- Derivar sementes por condição e réplica a partir de **100** para validação e **200** para auditoria. Registrar os valores efetivos nos manifestos. O algoritmo de derivação está [em aberto](pendencias.md#amostragem).
- Arredondar contagens de classes pelos maiores restos, preservando o tamanho total. Verificar previamente a disponibilidade de cada estrato para as cinco réplicas. Se faltar capacidade, registrar a insuficiência antes de qualquer alteração.
- Preservar IDs e violações introduzidas em ambos os lotes para conferência independente. Submeter o mesmo candidato às cinco configurações. São 30 pares, 150 decisões principais e uma auditoria por par.

## Eficiência

A [§ 3.2.8, pp. 36–37](tcc.md#sec-3-2-8) prevê um lote fixo íntegro da validação por tamanho (60, 600 e 6.000), com as três classes e composição próxima à referência. A variação investigada é o volume. As cinco repetições por configuração reutilizam cada lote, com nova execução da inferência quando habilitada. O [plano de medição](avaliacao.md#eficiencia) trata da ordem e do pareamento.
