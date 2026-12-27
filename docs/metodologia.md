# Metodologia científica e experimental

**Leitura obrigatória antes de decisões técnicas.** Esta síntese segue o [capítulo 3, pp. 24–38](tcc.md#sec-3) e a [Figura 4, p. 24](tcc.md#figura-4). Os números descrevem o protocolo proposto. Consulte as [pendências](pendencias.md) antes de fixar escolhas em aberto.

## Desenho controlado

| Experimento | Fatores | Unidade e comparação |
| --- | --- | --- |
| Eficácia | Configuração e condição dos dados | Uma decisão por configuração e lote candidato, comparada a uma auditoria por réplica. A sensibilidade varia o rigor sobre as mesmas evidências. |
| Eficiência | Configuração e tamanho do lote íntegro | Uma execução real por configuração dentro de cada bloco de tamanho e repetição. O custo adicional é pareado com A. |

Manter comuns o classificador, o preparo dos dados e as etapas funcionais. Fixar código, modelo, sementes e parâmetros antes dos testes finais. Nenhum resultado de validação ou auditoria pode orientar a escolha do artefato, o ajuste de limiares ou a revisão retrospectiva das regras. [§ 3.2, p. 26](tcc.md#sec-3-2).

## Base de estudo

A [§ 3.2.1, pp. 26–27](tcc.md#sec-3-2-1) descreve [test_clean_concat_200.csv](../data/test_clean_concat_200.csv) com 80.518 registros, 37.817 repositórios e anos de 2007 a 2021. A coluna `text` reúne data de criação, associação do autor, repositório, título e corpo. A coluna `labels` contém o código da classe. Conferir o mapeamento no projeto, no artefato e na inferência.

1. Identificar ausências, textos vazios, rótulos inválidos, duplicatas e conflitos. A análise inicial relata 159 duplicatas integrais excedentes e 137 **textos distintos** com rótulos conflitantes. Essas contagens têm unidades diferentes.
2. Excluir grupos com conflito e manter uma ocorrência de cada registro restante. O TCC prevê 80.084 registros, dos quais 40.109 têm código 0, 33.036 código 1 e 6.939 código 2. Investigar divergências sem forçar a contagem.
3. Preservar o texto pré-processado para o CatIss. Extrair tempo e repositório separadamente. Registrar identificadores, versão, assinaturas dos arquivos e operações de limpeza. Verificar a origem da partição de teste e, quando possível, a separação em relação ao treino. Documentar a impossibilidade de confirmação como ameaça à validade.

## Partições e fronteiras de uso

Amostragem aleatória estratificada por classe e período (antes de 2021 ou em 2021), semente **42**. Os percentuais abaixo incidem sobre a base consolidada. As três primeiras linhas compõem os 30% de referência e calibração. [§ 3.2.2, pp. 27–28](tcc.md#sec-3-2-2) e [Figura 5](tcc.md#figura-5).

| Destino | Fração | Uso autorizado pelo desenho |
| --- | ---: | --- |
| Piloto | 5% | Selecionar a implementação de inferência |
| Referência | 12,5% | Medir desempenho de referência, definir vocabulário e distribuições |
| Calibração | 12,5% | Estimar quantis por tamanho de lote |
| Validação experimental | 30% | Formar lotes candidatos compartilhados por A–E e lotes íntegros para medir custo |
| Auditoria independente | 40% | Estimar a adequação em condições equivalentes com registros distintos |

Conferir disjunção por identificador **e** texto consolidado. Documentar contagens, IDs e distribuições. Um mesmo repositório pode aparecer em mais de uma partição, o que limita a generalização. Os rótulos servem à organização e à avaliação dos lotes e nunca entram como atributo do classificador.

## Piloto e congelamento

A [§ 3.2.3, pp. 28–29](tcc.md#sec-3-2-3) compara em CPU o CatIss original FP32, ONNX Runtime FP32 e ONNX com quantização dinâmica INT8 nas operações compatíveis. Sem ajuste de pesos. Usar o mesmo lote estratificado de 600 registros do piloto, três repetições por alternativa e ordem balanceada por rotação. Fixar ambiente equivalente, tokenização, lote de inferência e threads.

- Medir duração da inferência, pico de memória, Macro-F1 e revocação por classe. Descartar alternativas incompatíveis ou com perda superior a 0,01 frente ao original em **qualquer** das quatro métricas preditivas. A tolerância operacional não demonstra equivalência estatística.
- Selecionar a menor mediana de duração entre as elegíveis. Desempatar por menor pico de memória e depois pela implementação original. Manter a original se nenhuma otimização for elegível. Relatar o piloto separadamente.
- Antes do baseline, registrar hash, formato, precisão, versões e parâmetros de execução. Congelar a mesma versão para referência, calibração, A–E e auditoria. O custo observado fica condicionado a essa escolha.

## Sequência experimental

1. Caracterizar a referência e [calibrar os gates](quality-gates.md#calibracao) com as partições próprias. Definir previamente o protocolo de auditoria, incluindo validação da margem proposta.
2. Verificar a viabilidade dos [cenários](cenarios-experimentais.md), registrar lotes e transformações. Testar a equivalência do reaproveitamento de predições antes da avaliação final.
3. Avaliar a eficácia e confrontar as decisões com a auditoria fixa. Reaplicar os níveis de rigor somente aos indicadores disponíveis.
4. Medir a eficiência em execuções separadas e sem reaproveitamento de predições. Consolidar as duas análises com suas limitações segundo [avaliação](avaliacao.md).

A seleção no piloto, as réplicas de dados, a variação dos limiares e as repetições operacionais respondem a perguntas distintas. Somá-las como observações independentes distorceria o desenho das [§§ 3.2.4–8, pp. 29–38](tcc.md#sec-3-2-4).
