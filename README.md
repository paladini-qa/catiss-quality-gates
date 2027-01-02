# Quality gates na pré-implantação do CatIss

**Proposta de TCC de Vitor Paladini** · Ciência da Computação · UTFPR, Medianeira · 2026

Orientação do Prof. Dr. Everton Coimbra de Araújo

Quais falhas justificam bloquear uma implantação e quanto custa detectá-las? A pesquisa compara cinco configurações de CI/CD usando o CatIss, classificador de issues do GitHub em bug, melhoria e dúvida. O estudo pretende verificar se os gates identificam lotes inadequados e quantos lotes adequados acabam bloqueados.

**Estado do projeto** — A [etapa 4](docs/4-cenarios-adversos.md) gerou e verificou 30 pares de lotes para S0–S5. A próxima etapa é o [desenvolvimento dos pipelines](docs/5-pipelines.md). A avaliação dos gates ainda está planejada.

A [etapa 1](docs/1-preparacao-base-dados.md) consolidou 80.084 registros. A [etapa 2](docs/2-particionamento-dados.md) separou os cinco conjuntos por classe e período e verificou a ausência de IDs e textos compartilhados. A [etapa 3](docs/3-preparacao-otimizacao-catiss.md) selecionou e congelou o CatIss original em PyTorch FP32.

## Roteiro de leitura

Comece pelo [PDF original](TCC_VITOR_PALADINI.pdf), fonte primária, ou pelo [sumário navegável da transcrição](docs/tcc.md#pdf-6). As referências nos guias usam a paginação impressa. Para trabalhar com agentes, consulte [AGENTS.md](AGENTS.md) e leia a metodologia antes de tomar decisões técnicas.

| Pergunta | Guia |
| --- | --- |
| Qual é o problema e o que está fora do escopo? | [Contexto](docs/contexto.md) |
| Como isolar dados, escolher o artefato e controlar os experimentos? | [Metodologia](docs/metodologia.md) |
| O que precisa ser desenvolvido e em que ordem? | [Requisitos](docs/requisitos.md) e [plano de implementação](docs/plano-de-implementacao.md) |
| Quais etapas são comuns e quando a implantação é autorizada? | [Arquitetura](docs/arquitetura.md) e [quality gates](docs/quality-gates.md) |
| Como simular as condições e medir as decisões e os custos? | [Cenários experimentais](docs/cenarios-experimentais.md) e [avaliação](docs/avaliacao.md) |
| Quais escolhas precisam de validação? | [Pendências](docs/pendencias.md) |

<a id="etapas"></a>

## Registros das etapas

Cada documento reúne o histórico de trabalho, as verificações e o ponto de retomada da etapa. O nome do arquivo sem a extensão `.md` identifica a branch correspondente. Cada nova branch parte do último commit da anterior.

| Etapa | Registro de trabalho | Fonte no TCC |
| --- | --- | --- |
| 1 | [Preparação da base de dados e extração](docs/1-preparacao-base-dados.md) | § 3.2.1, pp. 26–27 |
| 2 | [Particionamento dos dados](docs/2-particionamento-dados.md) | § 3.2.2, pp. 27–28 |
| 3 | [Preparação e otimização do modelo CatIss](docs/3-preparacao-otimizacao-catiss.md) | § 3.2.3, pp. 28–29 |
| 4 | [Indução de cenários adversos](docs/4-cenarios-adversos.md) | § 3.2.4, pp. 29–31 |
| 5 | [Desenvolvimento e execução dos pipelines](docs/5-pipelines.md) | § 3.2.5, pp. 31–33 |
| 6 | [Avaliação da eficácia e auditoria independente](docs/6-eficacia-auditoria.md) | § 3.2.6, pp. 34–35 |
| 7 | [Adequação das decisões e análise de sensibilidade](docs/7-adequacao-sensibilidade.md) | § 3.2.7, pp. 35–36 |
| 8 | [Avaliação da eficiência operacional e consolidação dos resultados](docs/8-eficiencia-consolidacao.md) | § 3.2.8, pp. 36–38 |

## Experimentos propostos

- **Eficácia.** Comparar testes funcionais, acurácia, validação de dados, desempenho preditivo e validação combinada. Nos seis cenários, confrontar as decisões com uma auditoria independente e investigar o efeito do rigor dos limiares.
- **Eficiência.** Medir duração, tempo de CPU e pico de memória em lotes íntegros de três tamanhos no GitHub Actions. Comparar cada configuração com a referência funcional no mesmo bloco de execução.

## Organização do repositório

| Caminho | Conteúdo |
| --- | --- |
| [docs/](docs/) | Transcrição, [figuras extraídas](docs/figuras/) e base de conhecimento do TCC |
| [catiss/](catiss/) e [tests/](tests/) | Preparação e particionamento da base, piloto, geração dos cenários e testes automatizados |
| `artifacts/` | Arquivos gerados e bases externas locais, ignorados pelo Git |
| [data/](data/README.md) | Dados de teste pré-processados do CatIss e instruções originais de acesso aos conjuntos |
| [model/](model/README.md) | Configurações, arquivos do tokenizador e informações para obter o modelo salvo |
| [notebooks/](notebooks/README.md) | Pré-processamento, treinamento e avaliação do projeto original |
| [results/](results/README.md) | Relatório histórico da competição e evidências de [preparação](results/etapa-1/), [particionamento](results/etapa-2/), [piloto](results/etapa-3/) e [cenários](results/etapa-4/) |

## Origem e créditos do CatIss

O [CatIss de Maliheh Izadi](https://github.com/MalihehIzadi/catiss) venceu a competição de ferramentas do [NLBSE 2022](https://nlbse2022.github.io/). O trabalho original removeu duplicatas, limpou e truncou os dados e ajustou o RoBERTa por quatro épocas. O F1 micro de **87,2%** em mais de 80 mil issues pertence àquela avaliação ([§ 2.6, p. 21](docs/tcc.md#pdf-22)). A autora disponibilizou o [modelo salvo e os dados tratados](https://drive.google.com/drive/folders/1jgV4U41-2acctpc6jH5DWL3fF5V6bKF8?usp=sharing).

O README original relata treinamento de 4 h 20 min em Ubuntu 16.04 de 64 bits, duas GeForce RTX 2080, AMD Ryzen Threadripper 1920X e 64 GB de RAM. O TCC prevê inferência em CPU. Veja a [licença do repositório](LICENSE) e a [atribuição da proposta na folha de rosto](docs/tcc.md#pdf-2).

Para citar o CatIss, consulte [CITATION.cff](CITATION.cff) e Izadi, M. (2022). [CatIss: An Intelligent Tool for Categorizing Issues Reports using Transformers](http://dx.doi.org/10.1145/3528588.3528662). NLBSE ’22, pp. 44–47.

<details>
<summary>Referências adicionais do projeto original</summary>

- Kallis, R., Chaparro, O., Di Sorbo, A. e Panichella, S. *NLBSE'22 Tool Competition*. The 1st International Workshop on Natural Language-based Software Engineering.
- Kallis, R., Di Sorbo, A., Canfora, G. e Panichella, S. (2019). *Ticket tagger: Machine learning driven issue classification*. ICSME, pp. 406–409.
- Kallis, R., Di Sorbo, A., Canfora, G. e Panichella, S. (2021). *Predicting issue types on GitHub*. Science of Computer Programming, 205, 102598.
- Izadi, M., Akbari, K. e Heydarnoori, A. (2022). [Predicting the objective and priority of issue reports in software repositories](https://link.springer.com/article/10.1007/s10664-021-10085-3). Empirical Software Engineering, 27(2), 1–37.

</details>
