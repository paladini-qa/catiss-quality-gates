# Contexto da pesquisa

Vitor Paladini propõe avaliar *quality gates* na pré-implantação de modelos de aprendizado de máquina. A aplicação experimental é o CatIss, classificador de issues do GitHub baseado em RoBERTa, com três categorias (bug, melhoria e dúvida). A proposta é do curso de Ciência da Computação da UTFPR, Medianeira, 2026, orientada pelo Prof. Dr. Everton Coimbra de Araújo. [Folha de rosto](tcc.md#pdf-2) e [§ 3.1.1, p. 25](tcc.md#sec-3-1-1).

## Problema

Uma aplicação pode carregar e devolver uma categoria válida mesmo quando classifica mal as issues. Por exemplo, com mais bugs no lote, a acurácia global pode ocultar perdas nas classes minoritárias. Por outro lado, uma mudança no vocabulário ou nas frequências das classes pode ocorrer sem queda preditiva. Bloquear toda mudança também tem custo. [Introdução e justificativa, pp. 6–8](tcc.md#sec-1).

A lacuna identificada na literatura examinada é a avaliação conjunta da contribuição individual e combinada das validações, do efeito dos limiares e do custo de execução. O [Quadro 1, p. 23](tcc.md#quadro-1) delimita essa comparação. O F1 micro de 87,2% citado para Izadi (2022) é histórico e não estabelece um limiar para a pesquisa ([§ 2.6, p. 21](tcc.md#pdf-22)).

## Objetivos e evidências esperadas

O objetivo geral é avaliar a adequação das aprovações e dos bloqueios e o impacto dos gates na eficiência de CI/CD. A tabela relaciona os objetivos da [§ 1.1, p. 7](tcc.md#sec-1-1) aos documentos que orientam sua verificação.

| Objetivo específico | Evidência planejada |
| --- | --- |
| a) Comparar mecanismos individuais e combinados | [Pipeline parametrizado e configurações A–E](arquitetura.md) |
| b) Simular problemas de integridade e mudanças de distribuição | [Lotes S0–S5 e manifestos](cenarios-experimentais.md) |
| c) Investigar o efeito dos critérios de aceitação | [Decisões sob três níveis de rigor](quality-gates.md) |
| d) Medir a identificação de condições inadequadas | [Auditoria independente e matriz operacional](avaliacao.md#eficacia) |
| e) Quantificar o custo das validações | [Duração adicional, CPU e memória](avaliacao.md#eficiencia) |

## Alcance das conclusões

O estudo usa lotes previamente rotulados e uma única implementação congelada após o piloto. A implantação consiste em disponibilizar o artefato no ambiente experimental. Ficam fora do escopo novo treinamento, operação de serviço em produção, monitoramento contínuo e avaliação do ciclo completo de MLOps. A versão disponível é uma proposta. Não há resultados finais dos experimentos no PDF. Ver [§ 3.1.4, p. 26](tcc.md#sec-3-1-4), [§§ 3.2.2–3, pp. 28–29](tcc.md#pdf-29) e [§ 3.2.8, p. 38](tcc.md#pdf-39).

As páginas citadas na base são as impressas. A p. 6 corresponde à página física 7 do [PDF primário](../TCC_VITOR_PALADINI.pdf). Consulte a [metodologia](metodologia.md) antes de decidir como implementar qualquer etapa.
