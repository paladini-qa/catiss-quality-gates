# Critérios de aceitação e regras de decisão

A [§ 3.2.5, pp. 31–33](tcc.md#sec-3-2-5) determina a política de pré-implantação. A [auditoria independente](avaliacao.md#auditoria) julga a adequação posteriormente. Sua margem não participa da decisão do pipeline.

## Configurações e precedência

Todas executam os testes funcionais da [arquitetura](arquitetura.md). A letra da configuração D indica desempenho preditivo. A regra de distribuição, também chamada D no texto, pertence a C e E. Ver [Quadro 3, p. 32](tcc.md#quadro-3).

| Configuração | Após os testes comuns | Condição de bloqueio do lote |
| --- | --- | --- |
| A · Tradicional | Nenhum exame do candidato | Nenhuma específica do lote |
| B · Acurácia | Calcular acurácia global | Acurácia estritamente abaixo do limite |
| C · Dados | Integridade → distribuição | Qualquer violação de integridade |
| D · Desempenho | Macro-F1 e três revocações | Pelo menos uma das quatro métricas abaixo do respectivo limite |
| E · Combinada | Integridade → distribuição → desempenho de D | Violação de integridade ou reprovação preditiva |

1. **Integridade.** Exigir identificador único, campo textual presente e não vazio após remover espaços e rótulo em uma das três classes. Em C e E, interromper na violação, sem executar as verificações seguintes.
2. **Distribuição.** Comparar JSD lexical e DTV de classes com a referência. Qualquer valor estritamente superior ao respectivo limiar gera alerta. Em E, prosseguir para desempenho se as verificações obrigatórias anteriores foram concluídas com sucesso. O alerta isolado não bloqueia.
3. **Predição.** Igualdade com o limite satisfaz o critério. Em D e E, ausência de classe verdadeira que impeça revocação obrigatória resulta em `error`. Classe presente sem acertos tem revocação zero. Com classe presente e sem predições para ela, F1 vale zero. Em B e D, dado inválido que inviabilize inferência ou métrica válida gera `error`. Não corrigir, excluir ou imputar silenciosamente.

| Estado final | Significado | Disponibilizar artefato experimental? |
| --- | --- | --- |
| `pass` | Todos os critérios obrigatórios satisfeitos, sem alerta | Sim |
| `warning` | Todos satisfeitos, com desvio de distribuição em C ou E | Sim |
| `fail` | Critério obrigatório avaliado e reprovado, inclusive teste funcional em A–E | Não |
| `error` | Avaliação obrigatória não concluída por falha técnica | Não |

Assim, em E um alerta seguido de reprovação preditiva termina em `fail`. Preservar os indicadores e alertas emitidos, a causa e a etapa de encerramento. Marcar etapas não alcançadas como não executadas.

## Representação dos dados

Usar exclusivamente título e corpo no detector lexical. Separá-los pelos delimitadores originais, excluindo data, autor e repositório. Remover o marcador de corpo ausente apenas quando for o valor literal de ausência. Converter para minúsculas e tokenizar sequências alfanuméricas, preservando números e termos técnicos. Manter intacta a entrada do CatIss.

Fixar os 2.000 termos mais frequentes **da referência**, com desempate lexicográfico, e uma categoria para os demais. Somar as frequências por lote e normalizar pelo total de tokens no mesmo suporte. Congelar vocabulário e distribuições de referência. Impossibilidade de extração ou de construção da distribuição é falha de avaliação.

- **JSD** é a média das divergências de Kullback-Leibler de cada distribuição lexical para a mistura de ambas em partes iguais, com logaritmos de base 2. Usar a divergência das [Eqs. 3–4, p. 15](tcc.md#eq-3). Verificar se uma biblioteca retorna a raiz quadrada.
- **DTV** é metade da soma das diferenças absolutas entre as proporções dos rótulos verdadeiros por classe ([Eq. 5, p. 15](tcc.md#eq-5)). Ambos os indicadores variam de 0 a 1.

<a id="calibracao"></a>

## Calibração por tamanho e rigor

Após o [piloto](metodologia.md), obter predições e distribuições lexical e de classes da referência. Armazenar predições e contagens lexicais individuais da calibração. Gerar **10.000 amostras por tamanho** (60, 600 e 6.000) nessa partição, sem reposição dentro da amostra e com reutilização permitida entre amostras. Não impor proporções fixas. Marcar métricas afetadas por classes ausentes como não avaliáveis e reportar a frequência. Para calibrar o desempenho de D e E, usar apenas amostras com as três classes.

| Indicador | Quantil da distribuição de calibração | Comparação que produz efeito |
| --- | --- | --- |
| Acurácia | α | Valor menor bloqueia B |
| Macro-F1 e cada revocação | α/4 para cada métrica | Valor menor bloqueia D e E |
| JSD e DTV | 1 − α/2 para cada indicador | Valor maior alerta C e E |

Usar interpolação linear, preservar precisão integral, registrar parâmetros e sementes. A divisão de α segue Bonferroni, sem garantir a mesma taxa conjunta em novos lotes. O texto define **como obter** os limiares. Não fornece valores já calibrados. [§ 3.2.5, p. 33](tcc.md#pdf-34).

O nível principal de ambos os experimentos é **α = 0,05**. Na sensibilidade, comparar 0,025 (permissivo), 0,05 (intermediário) e 0,10 (rigoroso), com integridade fixa e sem selecionar o melhor nível depois. Ver [§ 3.2.7, p. 36](tcc.md#pdf-37) e [avaliação](avaliacao.md#eficacia).
