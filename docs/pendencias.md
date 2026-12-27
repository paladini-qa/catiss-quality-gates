# Pendências e decisões a validar

As questões abaixo estão abertas nesta versão. A coluna de ação indica como resolver a lacuna. Uma sugestão só muda o protocolo mediante aprovação explícita do autor. A numeração serve à rastreabilidade local.

## Decisões científicas

<a id="metricas"></a>

| ID e origem | Questão | Ação antes da etapa afetada |
| --- | --- | --- |
| P01 · [§ 3.2.6, pp. 34–35](tcc.md#sec-3-2-6) | A margem proposta de 0,05 absoluto para Macro-F1 e cada revocação é aceitável? | Validar com o autor antes dos testes finais. Registrar a justificativa e eventual requisito de negócio. Sem requisito externo, limitar a conclusão ao critério experimental |
| P02 · [§ 2.4.1, p. 16](tcc.md#sec-2-4-1) e [§ 3.2.5, pp. 31–33](tcc.md#sec-3-2-5) | A Eq. 6 usa VP e VN em forma binária, mas B pede acurácia global multiclasse. A Eq. 9 pode produzir 0/0 quando há predições e nenhum acerto | Confirmar a proporção global de acertos para B e a convenção de F1 nesse caso. Preservar as regras explícitas para classe presente sem predições e classe verdadeira ausente |
| P03 · [§ 3.2.6, p. 35](tcc.md#pdf-36) | Se uma métrica for impossível de estimar e outra tiver Uₘ < −δ, as redações de inadequada e inconclusiva podem se sobrepor | Definir precedência para essa combinação. A violação estrutural obrigatória já determina inadequação |
| P04 · [§§ 3.2.2 e 3.2.8, pp. 27 e 36–37](tcc.md#sec-3-2-8) | A [etapa 2](2-particionamento-dados.md) confirmou a capacidade dos estratos para a calibração e as cinco réplicas. Os runners comportam os tamanhos e as cinco repetições? | Realizar o ensaio preliminar previsto. Submeter ao autor qualquer mudança de volume, composição ou repetição |

<a id="amostragem"></a>

## Definições necessárias à reprodução

O TCC fixa parte das escolhas. Investigar primeiro os arquivos e as evidências disponíveis. Solicitar validação para as opções que possam alterar população, medições, parâmetros ou decisões.

| ID e fonte | O que falta fixar ou comprovar |
| --- | --- |
| P05 · [§ 3.2.1, pp. 26–27](tcc.md#sec-3-2-1) | A [etapa 1](1-preparacao-base-dados.md) confirmou a origem do teste e a codificação na base, definiu IDs e documentou a interseção com o treino bruto. O [config.json](../model/config.json) usa nomes genéricos. Conferir no piloto o alinhamento da saída do classificador com os códigos. A composição efetiva do treino dos pesos permanece incerta. Qualquer alteração da população por causa das URLs comuns exige aprovação do autor. |
| P06 · [§§ 3.2.2–5, pp. 27–33](tcc.md#sec-3-2-2) | A [etapa 2](2-particionamento-dados.md) registra o gerador, a ordem e o arredondamento das divisões da base. Faltam os desempates das cotas de classe dos lotes, a derivação das sementes 100/200 e as sementes efetivas para piloto, calibração, bootstrap e lotes de eficiência. Fixar como aproximar a composição da referência e como selecionar e representar as violações individuais de S1 |
| P07 · [§§ 3.1.2 e 3.2.3, pp. 25 e 28–29](tcc.md#sec-3-2-3) | Confirmar origem, disponibilidade e hash dos pesos. O [inventário do modelo](../model/README.md) remete ao Drive. Fixar versões, tokenizador, comprimento máximo, lote de inferência, threads, rotação inicial do piloto e comparação de picos de memória entre repetições. Esclarecer empate persistente apenas entre otimizações se o original não estiver empatado |
| P08 · [§ 3.2.5, p. 33](tcc.md#pdf-34) | O notebook concatena marcadores textuais como `title` e `body`. Verificar o literal de corpo ausente, colisões com palavras no conteúdo e como tokenizar termos técnicos com pontuação. Validar amostras antes de congelar o vocabulário |
| P09 · [§§ 3.1.4 e 3.2.5, pp. 26 e 31–32](tcc.md#sec-3-1-4) | Definir entrada fixa e contrato de saída do teste funcional, imagem do runner, política comum de cache e instalação, forma de disponibilização experimental e formato de manifestos e artefatos |
| P10 · [§ 3.2.8, pp. 36–37](tcc.md#sec-3-2-8) | Especificar instrumentação, unidades e limites dos processos medidos, fronteiras de tempo, tratamento de reexecuções e diagnóstico de dependência temporal e de blocos incomparáveis antes de estimar intervalos |

Os valores numéricos dos limiares e a versão vencedora do piloto são saídas futuras do protocolo. Não preencher esses campos por suposição.

<a id="fonte"></a>

## Fonte e conversão

- **Estrutura.** A [§ 1.3, p. 9](tcc.md#sec-1-3) anuncia capítulos 4 e 5. O [sumário](tcc.md#pdf-6) e o corpo disponível terminam no capítulo 3, seguido das referências. A folha de rosto identifica uma proposta. Confirmar a versão quando houver texto final.
- **Citação e referências.** O trecho “??Vasikarla” é visível na [p. 11](tcc.md#pdf-12). A [p. 41](tcc.md#pdf-42) lista duas entradas de Kreuzberger, Kühl e Hirschl com o mesmo endereço e datas de acesso distintas. As citações 2023a e 2023b foram preservadas. Cabe ao autor revisar a bibliografia na fonte.
- **Extração.** A camada textual separa expoentes, índices, sinais de desigualdade, frações e alguns diacríticos. A transcrição recompõe a notação pelas páginas renderizadas, junta palavras e URLs e mantém a numeração original. As imagens contêm texto próprio. Em caso de dúvida gráfica, consultar o [PDF](../TCC_VITOR_PALADINI.pdf).
- **Integridade.** O PDF encontrado na raiz tem 43 páginas e SHA-256 `49213F2482DB04AEEABDCCA2E663373A87A5A970FE53C852EC0E51296A9904D8`. Uma versão diferente exige nova conferência das páginas e da documentação derivada.
