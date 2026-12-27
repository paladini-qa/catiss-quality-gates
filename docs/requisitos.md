# Requisitos técnicos e funcionais

Os identificadores R01–R12 são convenções desta documentação para rastrear o que o TCC prevê. A última coluna sugere evidências de verificação para o desenvolvimento futuro. A [metodologia](metodologia.md) rege a interpretação e as [pendências](pendencias.md) delimitam o que ainda depende de validação.

## Dados e modelo

| ID | Requisito derivado do TCC | Fonte impressa | Evidência de verificação |
| --- | --- | --- | --- |
| R01 | Consolidar a base, tratar duplicatas e conflitos, preservar entradas e verificar proveniência e codificação | [§ 3.2.1, pp. 26–27](tcc.md#sec-3-2-1) | Relatório de limpeza, IDs, assinaturas, mapeamento e limitações |
| R02 | Isolar piloto, referência, calibração, validação e auditoria por estratificação conjunta | [§ 3.2.2, pp. 27–28](tcc.md#sec-3-2-2) | Contagens e distribuições por estrato, interseções vazias por ID e texto |
| R03 | Comparar alternativas em CPU e congelar o CatIss selecionado sem novo treinamento | [§ 3.2.3, pp. 28–29](tcc.md#sec-3-2-3) | Medições individuais, justificativa da seleção, parâmetros e hash |
| R04 | Produzir os [cenários](cenarios-experimentais.md) com a mesma condição em lotes distintos | [§ 3.2.4, pp. 29–31](tcc.md#sec-3-2-4) | Composições, sementes, sobreposições permitidas e manifesto de violações |

## Automação e decisões

| ID | Requisito derivado do TCC | Fonte impressa | Evidência de verificação |
| --- | --- | --- | --- |
| R05 | Executar rotinas Python fora do notebook e parametrizar A–E no GitHub Actions com condições equivalentes | [§ 3.1, pp. 25–26](tcc.md#sec-3-1) | Execuções comparáveis da [arquitetura](arquitetura.md), com versões e ambiente identificados |
| R06 | Aplicar testes funcionais comuns independentes do candidato e somente os mecanismos habilitados | [§ 3.2.5, pp. 31–32](tcc.md#sec-3-2-5) | Traços por configuração comparados ao Quadro 3 |
| R07 | Congelar referência e calibrar por tamanho e nível sem usar os lotes finais | [§ 3.2.5, p. 33](tcc.md#pdf-34) | Vocabulário, distribuições, quantis com precisão integral e frequência de amostras não avaliáveis |
| R08 | Obedecer à [política de decisão](quality-gates.md), registrar término e condicionar a disponibilização ao estado | [§ 3.2.5, pp. 32–33](tcc.md#pdf-33) | Casos de fronteira, erro técnico, interrupção e autorização |

## Experimentos e análise

| ID | Requisito derivado do TCC | Fonte impressa | Evidência de verificação |
| --- | --- | --- | --- |
| R09 | Avaliar cada candidato uma vez por configuração e auditar cada réplica independentemente | [§ 3.2.6, pp. 34–35](tcc.md#sec-3-2-6) | Decisões ligadas à auditoria fixa e equivalência do reaproveitamento se utilizado |
| R10 | Quantificar eficácia por configuração e variar o rigor preservando evidências e exclusões | [§ 3.2.7, pp. 35–36](tcc.md#sec-3-2-7) | Matrizes, denominadores, alertas, falhas, inconclusivos e comparação de níveis |
| R11 | Executar e medir a eficiência em blocos pareados com A e sem compartilhar predições | [§ 3.2.8, pp. 36–37](tcc.md#sec-3-2-8) | Ordem de execução, tempos, CPU, memória e diferenças por bloco |
| R12 | Consolidar versões, condições, decisões, custos, incertezas e ameaças à validade | [§ 3.2.8, pp. 37–38](tcc.md#pdf-38) | Relatório rastreável aos registros individuais, conforme [avaliação](avaliacao.md) |

A proposta não fixa uma taxa mínima de sucesso dos gates, um teto de duração ou um ganho esperado. A aceitação do trabalho técnico depende de fidelidade ao protocolo, inclusive quando um resultado for desfavorável ou inconclusivo.
