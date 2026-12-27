# Avaliação e coleta de resultados

O protocolo separa a classificação de uma issue, a decisão sobre um lote e o custo de uma execução. As unidades, denominadores e fontes de incerteza são diferentes. [§ 2.4, pp. 15–19](tcc.md#sec-2-4) e [§§ 3.2.6–8, pp. 34–38](tcc.md#sec-3-2-6).

## Desempenho do classificador

Confrontar rótulos verdadeiros e predições na matriz de confusão multiclasse. Registrar acurácia global e, para cada classe k contra as demais, precisão, revocação e F1. Macro-F1 é a média aritmética dos F1 das três classes com pesos iguais. A composição do lote pode alterar a precisão e, por consequência, o Macro-F1. [Eqs. 6–10, pp. 16–17](tcc.md#eq-6).

A descrição da acurácia global fala em proporção de acertos. A Eq. 6 apresenta a expressão binária com VP e VN. Conferir a [pendência sobre a interpretação multiclasse](pendencias.md#metricas) antes da implementação. Respeitar os [casos de ausência de classe e de ausência de acertos](quality-gates.md) e identificar explicitamente resultados não avaliáveis.

Durante a medição, calcular somente o que a configuração exige. Para eficácia e auditoria, complementar métricas a partir de predições armazenadas quando houver avaliação válida, inclusive em condições bloqueadas. Preservar a distinção entre cálculo posterior e etapa realmente executada.

<a id="auditoria"></a>

## Auditoria independente

A [§ 3.2.6, pp. 34–35](tcc.md#sec-3-2-6) estabelece uma única classificação por réplica, fixa para A–E e para todos os níveis de rigor. A auditoria não alimenta o gate.

1. Conferir por rotina independente os IDs e violações do manifesto de transformações do candidato e da auditoria. Violação obrigatória no próprio candidato basta para inadequação estrutural. Em S1, não inferir perda preditiva em dados íntegros.
2. Nos demais cenários, avaliar no lote distinto da auditoria, sob a mesma condição. Para o Macro-F1 e cada revocação, calcular **Δₘ = m(auditoria) − m(referência)**. A margem **δ = 0,05** (cinco pontos percentuais absolutos) é uma proposta a validar previamente. É independente dos quantis dos gates. A comparação é relativa ao baseline e não certifica qualidade absoluta em produção.
3. Fazer 10.000 reamostragens bootstrap com reposição, separadas para referência e auditoria. Reamostrar pares de rótulo verdadeiro e predição, estratificando pelo rótulo e preservando as proporções de cada conjunto. Estimar para cada diferença um intervalo percentílico individual de 98,75% com limites Lₘ e Uₘ. Bonferroni dá cobertura conjunta nominal de 95% **por réplica**, sob as premissas do método.
4. Registrar antes dos testes os requisitos, sementes e método dos intervalos. Aplicar as condições da p. 35 sem recalibrá-las após observar as decisões.

| Classificação | Evidência |
| --- | --- |
| Adequada | Sem violação de integridade e Lₘ ≥ −δ em todas as quatro métricas |
| Inadequada | Violação obrigatória de integridade ou Uₘ < −δ em pelo menos uma métrica |
| Inconclusiva | Sem violação obrigatória e evidência insuficiente para as condições anteriores, ou impossibilidade de estimar métrica necessária conforme a p. 35 |

Desvio de distribuição isolado não decide a adequação. A estimativa representa a condição dos lotes, sujeita à representatividade e à dependência entre issues do mesmo repositório. A [situação com evidências simultâneas](pendencias.md#metricas) precisa de validação.

<a id="eficacia"></a>

## Eficácia e análise de sensibilidade

Avaliar uma vez cada combinação de candidato e configuração. Os [30 candidatos](cenarios-experimentais.md) produzem 150 decisões no nível principal. Cruzar cada uma com a auditoria correspondente. As 30 auditorias continuam sendo 30 observações, mesmo quando reutilizadas. [Figura 3, p. 17](tcc.md#figura-3) e [§ 3.2.7, pp. 35–36](tcc.md#sec-3-2-7).

| Decisão | Auditoria inadequada | Auditoria adequada |
| --- | --- | --- |
| Bloqueio (`fail`) | VP · bloqueio correto | FP · bloqueio indevido |
| Aprovação (`pass` ou `warning`) | FN · aprovação indevida | VN · aprovação correta |

**Bloqueio é a decisão positiva.** Relatar separadamente `error` e auditorias inconclusivas, excluindo-os da matriz. Publicar por configuração as contagens absolutas, os denominadores e as métricas das [Eqs. 11–14, pp. 17–18](tcc.md#eq-11). Denominador zero significa métrica não avaliável.

| Métrica | Cálculo |
| --- | --- |
| Sensibilidade | VP / (VP + FN) |
| Especificidade | VN / (VN + FP) |
| Precisão dos bloqueios | VP / (VP + FP) |
| Taxa de aprovações indevidas | FN / (VP + FN) |

Apresentar também, entre condições inadequadas, a proporção sem autorização por `fail` **ou** `error`. Caracterizar alertas por condição, indicador e frequência.

Reaplicar os [três níveis de rigor](quality-gates.md#calibracao) aos indicadores armazenados. Preservar lotes, predições, auditorias e decisões independentes dos limiares. Não reconstruir indicadores de etapas inalcançáveis nem repetir inferências só para mudar o rigor. São **até 450 classificações ao todo**, incluindo o nível principal, sem criar réplicas adicionais.

<a id="eficiencia"></a>

## Eficiência operacional

A [§ 3.2.8, pp. 36–38](tcc.md#sec-3-2-8) prevê 3 tamanhos × 5 repetições × 5 configurações = **75 execuções efetivas no GitHub Actions**, condicionadas à confirmação de viabilidade. Cada bloco reúne A–E no mesmo lote, tamanho e repetição, em sequência e sem concorrência intencional. Rotacionar uma permutação gerada com semente **300** para que cada configuração ocupe cada posição uma vez nas cinco repetições. Fixar imagem do runner, CPU equivalente, artefato, instalação e cache. Proibido compartilhar predições entre execuções cronometradas.

- Excluir a fila do GitHub Actions. Registrar duração efetiva total e trecho após a preparação do ambiente. Distinguir preparação, testes funcionais, integridade, distribuição, inferência, métricas e disponibilização do artefato quando executados. Auditoria e sensibilidade ficam fora da medição.
- Medir tempo de CPU e pico de memória dos processos de validação com instrumentação uniforme. Declarar limites das ferramentas. Separar execuções completas, interrupções antecipadas e falhas técnicas. Não atribuir tempo zero a etapa não executada.
- Para cada configuração c de B a E, subtrair a duração de A no **mesmo** tamanho n e repetição r, conforme a [Eq. 15, p. 37](tcc.md#eq-15). Reportar valores individuais, mediana, média, amplitude e intervalo interquartil das diferenças, além das medições por etapa e recursos.
- Em caráter exploratório, estimar intervalo percentílico de 95% para a diferença média com 10.000 reamostragens dos cinco blocos por tamanho, preservando pares com A. Com dependência temporal relevante ou falhas que impeçam blocos equivalentes, restringir a análise a estatísticas descritivas das observações comparáveis. Cinco repetições exigem cautela. Significância estatística não é o critério principal.

## Consolidação

Vincular condição, réplica, configuração, rigor, IDs e sementes dos lotes, versões de código, dados e modelo, métricas, decisão, motivo de término e recursos ([pp. 37–38](tcc.md#pdf-38)). Manter o vínculo com o bloco nas medições. Discutir conjuntamente eficácia e custo, explicitando incerteza da auditoria, reutilização de registros, limites lexicais, origem e composição dos dados e variabilidade dos runners. Restringir o custo ao artefato e volumes medidos. Só descrever custo em cenários adversos quando houver medições correspondentes.
