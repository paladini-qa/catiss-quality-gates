# Orientações para agentes

Este repositório reúne o CatIss original e o planejamento do TCC de Vitor Paladini sobre *quality gates* na pré-implantação. O objetivo é comparar a adequação das decisões e o custo operacional de cinco configurações de CI/CD com o classificador fixo. Os experimentos são propostos. Não apresentar números planejados ou resultados históricos do CatIss como evidência de execução do TCC.

## Escopo e autonomia

1. **Leia a [metodologia](docs/metodologia.md) antes de tomar decisões técnicas.** Siga as oito etapas das [§§ 3.2.1 a 3.2.8](docs/tcc.md#sec-3-2-1). O [PDF original](TCC_VITOR_PALADINI.pdf) é a fonte primária. Preserve o arquivo e cite seção e página impressa ao documentar requisitos.
2. Trabalhe na etapa solicitada. Resolva escolhas rotineiras de engenharia, como organização de módulos, nomes, testes e formato de arquivos, sem pedir aprovação quando preservarem o método. Evite ampliar a pesquisa com novas hipóteses, métricas ou experimentos.
3. Consulte as [pendências](docs/pendencias.md) conforme afetarem a etapa atual. Investigue primeiro os arquivos e as evidências disponíveis. Uma dúvida de uma etapa futura não impede o trabalho atual.
4. **Não altere parâmetros, métricas ou critérios científicos sem aprovação explícita de Vitor Paladini.** Se uma lacuna exigir uma escolha que afete a metodologia, apresente a decisão, a seção do TCC e o impacto. Continue as tarefas independentes enquanto aguarda a resposta.
5. Diferencie requisitos do TCC, sugestões de implementação, decisões aprovadas e resultados observados. Registre as decisões científicas aprovadas e seus efeitos em [pendências](docs/pendencias.md). Identifique a execução e os artefatos que sustentam cada resultado.

## Redação do TCC

**Somente os capítulos 4 e 5 podem receber atualizações de conteúdo no repositório acadêmico.** Preserve integralmente a introdução, o referencial teórico, os materiais e métodos e as demais seções existentes. Não altere o PDF da proposta nem a transcrição para refletir a execução.

- Registre resultados verificados e sua discussão no capítulo 4 (`capitulos/cap-resultados.tex`). Use o capítulo 5 (`capitulos/cap-consideracoes-finais.tex`) para limitações, conclusões sustentadas pelos resultados e trabalhos futuros.
- Antes de publicar, confira os números com as evidências da etapa e verifique que os capítulos 1 a 3 permanecem idênticos à versão original do TCC (`9cd9c1d`). Registre no histórico da etapa o commit acadêmico e as validações efetuadas.

<a id="registro"></a>

## Registro obrigatório de cada etapa

Cada etapa tem um arquivo em `docs/` com o nome da branch e a extensão `.md`. Consulte o [índice das oito etapas](README.md#etapas) e leia o histórico correspondente antes de começar ou retomar o trabalho.

**A cada intervenção, atualize o documento da etapa no mesmo commit das alterações**, inclusive em entregas parciais, correções e testes. Se o trabalho ficar interrompido, registre o ponto de retomada antes de encerrar a sessão. Preserve as entradas anteriores e mantenha a situação atual no topo.

Em cada entrada datada, descreva brevemente o que fez, os arquivos ou artefatos gerados, as decisões tomadas, as verificações executadas e seus resultados. Indique pendências e o próximo passo, quando houver. Vincule as evidências disponíveis e diferencie resultados observados de atividades planejadas. Evite repetir a metodologia.

## Branches por etapa

Use o mesmo nome de branch de etapa nos repositórios `paladini-qa/catiss-quality-gates` e `paladini-qa/tcc-vitor-paladini`. O software partiu de `chore/configuracao-agentes` e o TCC partiu da sua própria `main`. Em ambos, a primeira etapa é `1-preparacao-base-dados`. Cada etapa seguinte parte do último commit da etapa anterior **no respectivo repositório**.

1. Antes de encerrar uma etapa, confira a branch ativa, revise as alterações e execute as verificações pertinentes. Só marque a etapa como concluída e avance quando seu registro documentar o trabalho realizado e as verificações.
2. Consolide o trabalho da etapa na própria branch com Conventional Commits. Confira o commit final e se a árvore de trabalho está limpa. Preserve alterações alheias à etapa.
3. Se houver etapa seguinte, crie e ative a branch com `git switch -c <numero>-<nome-da-etapa>` a partir da branch recém-concluída. Use o nome do arquivo da próxima etapa sem a extensão `.md`. A síntese final do [plano](docs/plano-de-implementacao.md) integra a etapa 8 (§ 3.2.8).
4. Publique as branches de etapa nos dois repositórios. Confira em cada um se a nova branch e a anterior apontam para o mesmo commit na transição e se o remoto está sincronizado. Os hashes do software e do TCC são independentes. Informe os dois commits e a nova branch ativa. Aguarde a solicitação de trabalho da próxima etapa antes de iniciar sua implementação.

Mantenha as branches concluídas como pontos de retomada. Não apague nem reescreva seu histórico. Não volte à `main` nem faça merge entre etapas. Se a próxima branch já existir, confira o histórico antes de retomá-la e preserve os commits existentes.

## Onde consultar

| Quando | Documento |
| --- | --- |
| Entender objetivo, limites e autoria | [README](README.md) e [contexto](docs/contexto.md) |
| Verificar o protocolo antes de decidir | [Metodologia](docs/metodologia.md), [TCC transcrito](docs/tcc.md) e [PDF](TCC_VITOR_PALADINI.pdf) |
| Delimitar entregas, dependências e critérios de aceite | [Requisitos](docs/requisitos.md) e [plano](docs/plano-de-implementacao.md) |
| Trabalhar com inferência, CI/CD ou etapas compartilhadas | [Arquitetura](docs/arquitetura.md) |
| Alterar ou testar indicadores, calibração e estados | [Quality gates](docs/quality-gates.md) |
| Preparar lotes, réplicas, transformações ou sementes | [Cenários experimentais](docs/cenarios-experimentais.md) |
| Auditar, medir custo ou analisar incerteza | [Avaliação](docs/avaliacao.md) |
| Encontrar ambiguidade, ausência ou revisão solicitada | [Pendências](docs/pendencias.md) |

## Desenvolvimento e testes futuros

Estas são orientações de engenharia para tarefas autorizadas. Vincule cada alteração aos requisitos R01–R12 pertinentes e à seção do TCC. Analise os arquivos existentes antes de editar. Preserve dados, notebooks, modelo e relatórios originais. Mantenha as rotinas automatizadas independentes do Jupyter. Evite introduzir ferramentas citadas apenas no referencial teórico como dependências obrigatórias.

- Teste a limpeza, a disjunção por ID e texto, a estratificação e as transformações de S1 com exemplos controlados. Confira que rótulos verdadeiros não chegam ao classificador e que o detector lexical não altera sua entrada.
- Teste a matriz A–E, igualdade e ultrapassagem de limites, classes ausentes, zero acertos, falhas técnicas, etapas interrompidas e autorização do artefato. Preserve a distinção entre alerta, bloqueio e erro. Não descarte registros inválidos para obter aprovação.
- Verifique por integração a equivalência com o fluxo efetivo antes de reutilizar predições válidas na eficácia. Não compartilhe predições entre execuções cronometradas. Confira o pareamento com A, as exclusões da matriz operacional e os denominadores.
- Execute as verificações aplicáveis ao escopo. Informe o que foi verificado, falhou ou não pôde ser testado. Para documentação, valide referências internas, fórmulas, tabelas, totais e consistência com a fonte. Não invente comandos ou declare testes que não executou.

## Rastreabilidade e reprodução

Preserve versões e assinaturas da base, identificadores, operações de limpeza, partições, lotes, transformações e sementes efetivas. Registre revisão do código, ambiente, dependências, runner, cache, hash e formato do modelo, tokenização e parâmetros de inferência. Congele o artefato antes do baseline e o protocolo antes dos testes finais. Não use resultados finais para escolher limiares, cenários ou níveis de rigor.

Associe cada decisão à condição, réplica, lote, configuração, nível, indicadores, alertas, estado, motivo e etapa de término. Identifique etapas não executadas. Mantenha a auditoria independente e fixa por réplica. Separe piloto, eficácia, sensibilidade e medições operacionais. Registre tamanho, repetição, ordem, tempos e recursos nos blocos operacionais. Preserve evidências desfavoráveis e limitações.

Escreva documentação em português, em UTF-8, com nomes em minúsculas e hífens em `docs/`. Mantenha cada regra detalhada em um guia e use links nos demais.
