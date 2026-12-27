# Plano de implementação

**Planejamento para trabalho futuro.** A [Figura 4, p. 24](tcc.md#figura-4) e as [§§ 3.2.1–8](tcc.md#sec-3-2-1) orientam as etapas. A divisão em entregas, as dependências e os critérios de aceite abaixo são sugestões de engenharia para verificar os [requisitos](requisitos.md). Não constituem resultados ou novos limiares científicos.

Os [oito registros de etapa](../README.md#etapas) seguem as subseções do TCC. As entregas 8 e 9 abaixo pertencem à mesma etapa metodológica (§ 3.2.8).

| Entrega e fonte | Depende de | Entrega prevista | Aceite proposto |
| --- | --- | --- | --- |
| 1. Base · R01, pp. 26–27 | CSV, origem e investigação dos códigos | Base consolidada, relatório de limpeza e proveniência | IDs rastreáveis e entradas preservadas. Contagens confrontadas com o TCC e discrepâncias explicadas. Limitações do contraste com o treino registradas |
| 2. Partições · R02, pp. 27–28 | 1 e convenções de amostragem | Manifestos de cinco subconjuntos | Frações e estratos documentados, sem interseção de IDs ou textos. Capacidade para lotes conferida |
| 3. Piloto · R03, pp. 28–29 | 2, pesos e parâmetros de inferência confirmados | Comparativo separado e artefato congelado | Aplicar a seleção da [metodologia](metodologia.md), registrar incompatibilidades e reproduzir a escolha a partir das medições |
| 4. Cenários · R04, pp. 29–31 | 2–3 e composição da referência | Pares S0–S5 e manifestos de transformação | Conferir os [30 pares](cenarios-experimentais.md), proporções, sementes, disjunção exigida e alterações individuais de S1 |
| 5. Pipeline e calibração · R05–R08, pp. 25–26 e 31–33 | 2–3, definição das métricas e extração lexical | Fluxo parametrizado, baseline, limiares, testes e registros | Reproduzir o Quadro 3 e os quatro estados. Verificar a igualdade nos limiares, a interrupção por integridade e o isolamento da calibração |
| 6. Eficácia e auditoria · R09, pp. 34–35 | 4–5 e validação prévia da auditoria | Decisões principais e auditoria independente | Conciliar 150 decisões com 30 auditorias. Confirmar independência da conferência estrutural e a equivalência de predições reutilizadas, se aplicável |
| 7. Adequação e sensibilidade · R10, pp. 35–36 | 6 | Matrizes por configuração e comparação dos três níveis | Reconciliar contagens, exclusões e denominadores. Até 450 classificações sobre a mesma evidência, sem reconstrução de etapas |
| 8. Eficiência · R11, pp. 36–37 | 2–3 e 5, ensaio preliminar de viabilidade | Blocos de execuções reais e medições por etapa | Conferir o plano de 75 execuções, a rotação, o pareamento com A e o tratamento de falhas. Restringir a análise se os blocos não forem comparáveis |
| 9. Síntese · R12, pp. 37–38 | 7 e 8 | Relatório conjunto e inventário de evidências | Rastrear decisões e diferenças às suas entradas, explicitar incertezas e respeitar os [limites da análise](avaliacao.md) |

## Antes dos testes finais

- Resolver as [pendências](pendencias.md) que afetam cada etapa antes de consumir os dados correspondentes. Fixar a margem da auditoria e o método estatístico sem observar os resultados finais.
- Conferir o congelamento do modelo antes do baseline. Antes dos experimentos finais, identificar a versão do código, dos dados, do ambiente, das sementes, das regras e dos parâmetros. Registrar alterações autorizadas e suas consequências sobre evidências já geradas.
- Na execução preliminar, confirmar a viabilidade dos tamanhos e repetições. Se alguma combinação não for possível, documentar a causa e solicitar aprovação para qualquer revisão científica. Manter a avaliação operacional independente da eficácia.
