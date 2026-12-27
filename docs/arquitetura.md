# Arquitetura prevista

A proposta define **um pipeline parametrizado** no GitHub Actions, com cinco configurações e etapas comuns. A implantação é a disponibilização experimental do artefato autorizado. O desenho abaixo descreve responsabilidades lógicas. Arquivos, módulos concretos e divisão em jobs permanecem em aberto. [§ 3.1, pp. 25–26](tcc.md#sec-3-1) e [§ 3.2.5, pp. 31–33](tcc.md#sec-3-2-5).

## Fluxo e fronteiras

| Momento | Entrada e processamento | Saída ou limite |
| --- | --- | --- |
| Preparação | CSV CatIss → limpeza → partições disjuntas → piloto em CPU | [Base identificada e versão congelada](metodologia.md) |
| Referência e calibração | Obter baseline, vocabulário e distribuições. Estimar os quantis na partição de calibração | [Critérios fixos por tamanho e rigor](quality-gates.md#calibracao) |
| Montagem | Amostrar validação e auditoria separadamente, registrar transformações | [Lotes e manifestos](cenarios-experimentais.md) com identidades rastreáveis |
| Execução comum | Obter código, preparar ambiente, instalar dependências, carregar modelo, testar e preparar artefato | Mesma base funcional para A–E, independente do lote |
| Validação | Acionar apenas os mecanismos da [configuração recebida](quality-gates.md) | Estado, motivo, indicadores, etapas executadas e medições |
| Saída | Autorizar disponibilização só em `pass` ou `warning` | Preservar também evidências de bloqueios e erros como artefatos do workflow |
| Avaliação separada | Confrontar decisões com auditoria, variar rigor e consolidar custos | [Análises](avaliacao.md) fora da duração medida dos pipelines |

A, C, D e E formam a ablação para medir a contribuição dos mecanismos de dados e desempenho, separados e combinados. B é uma referência adicional por acurácia. O [Quadro 3, p. 32](tcc.md#quadro-3) é a matriz de ativação. A configuração A é a referência deste estudo e não representa todos os pipelines tradicionais.

## Tecnologias previstas no TCC

| Tecnologia | Responsabilidade |
| --- | --- |
| CatIss / RoBERTa | Classificar com artefato pré-treinado fixo. ONNX Runtime e quantização dinâmica são alternativas sujeitas ao piloto |
| Python e Jupyter Notebook | Exploração e análise em notebook. Rotinas automatizadas em módulos e scripts independentes do ambiente interativo |
| Pandas | Organizar registros, conferir integridade e consolidar indicadores |
| NumPy e SciPy | Amostragem, quantis, reamostragem, intervalos, JSD e DTV |
| Scikit-learn | Estratificação, representação lexical e métricas de classificação |
| GitHub Actions e YAML | Parametrização, execução em runners hospedados equivalentes e preservação de artefatos |

SonarQube, Great Expectations e TFDV são exemplos no [referencial, § 2.5, p. 20](tcc.md#pdf-21). Não há adoção obrigatória dessas ferramentas na metodologia.

## Controles de execução

Os testes funcionais verificam carregamento da aplicação, chamada de inferência com entrada válida fixa e formato de saída, sem depender do candidato. Aplicar políticas comuns de instalação e cache. Registrar versão do Python, dependências, tokenizador, tamanho máximo das entradas, lote de inferência, threads e identificação do modelo. O lote interno de inferência é um parâmetro distinto do tamanho do lote experimental.

Na eficácia, B, D e E podem compartilhar predições de lotes válidos somente com os mesmos módulos de cálculo e decisão e após teste de integração que comprove equivalência com o fluxo real. Preservar habilitação, ordem, interrupções e erros. Processar inválidos no fluxo próprio. Na eficiência, cada execução cronometrada realiza as inferências previstas na sua configuração. Reservar as predições e contagens individuais da calibração para a amostragem nessa etapa. [§§ 3.2.5–6, pp. 33–34](tcc.md#pdf-34) e [§ 3.2.8, p. 37](tcc.md#pdf-38).
