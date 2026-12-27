> **Nota de conversão** — Transcrição da [proposta original](../TCC_VITOR_PALADINI.pdf) de Vitor Paladini, UTFPR, 2026. O PDF prevalece. Os marcadores identificam as 43 páginas físicas e, a partir da introdução, as páginas impressas. Em palavras divididas entre páginas, o marcador seguinte vem após a palavra reunida. O sumário remete às seções transcritas.
>
> Foram recompostos parágrafos, palavras hifenizadas pela diagramação, nomes com diacríticos separados, endereços e fórmulas. Os quadros foram convertidos em tabelas e as cinco figuras extraídas do PDF. A tipografia e a paginação visual não são reproduzidas. A citação com “??” na p. 11 e as duas entradas de Kreuzberger et al. na p. 41 constam no original. Ver [pendências de leitura](pendencias.md#fonte).

<a id="pdf-1"></a><sup>[PDF 1](../TCC_VITOR_PALADINI.pdf#page=1)</sup>

UNIVERSIDADE TECNOLÓGICA FEDERAL DO PARANÁ

VITOR PALADINI

# AVALIAÇÃO DE QUALITY GATES NA PRÉ-IMPLANTAÇÃO DE MODELOS DE MACHINE LEARNING: UM ESTUDO EXPERIMENTAL NA CLASSIFICAÇÃO DE ISSUES DE DESENVOLVIMENTO

MEDIANEIRA

2026

versão 11.0 (abr. 25)

<a id="pdf-2"></a><sup>[PDF 2](../TCC_VITOR_PALADINI.pdf#page=2)</sup>

VITOR PALADINI

**AVALIAÇÃO DE QUALITY GATES NA PRÉ-IMPLANTAÇÃO DE MODELOS DE MACHINE LEARNING: UM ESTUDO EXPERIMENTAL NA CLASSIFICAÇÃO DE ISSUES DE DESENVOLVIMENTO**

**EVALUATION OF QUALITY GATES IN THE PRE-DEPLOYMENT OF MACHINE LEARNING MODELS: AN EXPERIMENTAL STUDY OF DEVELOPMENT ISSUE CLASSIFICATION**

Proposta de Trabalho de Conclusão de Curso de Graduação como requisito para obtenção do título de Bacharel do curso de Ciência da Computação da Universidade Tecnológica Federal do Paraná.

Orientador(a): Prof. Dr. Everton Coimbra de Araújo

MEDIANEIRA

2026

Esta licença permite compartilhamento, remixe, adaptação e criação a partir do trabalho, mesmo para fins comerciais, desde que sejam atribuídos créditos ao(s) autor(es). Conteúdos elaborados por terceiros, citados e referenciados nesta obra não são cobertos pela licença.

[CC BY 4.0 Internacional](https://creativecommons.org/licenses/by/4.0/deed.pt_BR)

<a id="pdf-3"></a><sup>[PDF 3](../TCC_VITOR_PALADINI.pdf#page=3)</sup>

## LISTA DE FIGURAS

- [Figura 1 – Diagrama de um ciclo DevOps completo](#figura-1) · 11

- [Figura 2 – Ciclo de vida do paradigma MLOps](#figura-2) · 13

- [Figura 3 – Matriz de confusão operacional](#figura-3) · 17

- [Figura 4 – Etapas Metodológicas](#figura-4) · 24

- [Figura 5 – Particionamento da base de dados experimental](#figura-5) · 28

<a id="pdf-4"></a><sup>[PDF 4](../TCC_VITOR_PALADINI.pdf#page=4)</sup>

## LISTA DE QUADROS

- [Quadro 1 – Dimensões abordadas nos trabalhos relacionados e na proposta](#quadro-1) · 23

- [Quadro 2 – Matriz dos cenários experimentais](#quadro-2) · 31

- [Quadro 3 – Mecanismos de validação por configuração experimental](#quadro-3) · 32

<a id="pdf-5"></a><sup>[PDF 5](../TCC_VITOR_PALADINI.pdf#page=5)</sup>

## LISTA DE ABREVIATURAS E SIGLAS

| Sigla | Significado |
| --- | --- |
| CDV | Continuous Data Validation |
| CI/CD | Continuous Integration / Continuous Delivery |
| CPU | Central Processing Unit |
| DTV | Distância de Variação Total |
| FN | Falso Negativo |
| FP | Falso Positivo |
| IA | Inteligência Artificial |
| JSD | Jensen-Shannon Divergence |
| ML | Machine Learning |
| MLOps | Machine Learning Operations |
| ONNX | Open Neural Network Exchange |
| VN | Verdadeiro Negativo |
| VP | Verdadeiro Positivo |
| YAML | YAML Ain’t Markup Language |

<a id="pdf-6"></a><sup>[PDF 6](../TCC_VITOR_PALADINI.pdf#page=6)</sup>

## SUMÁRIO

| Seção | Página |
| --- | --- |
| [1 INTRODUÇÃO](#sec-1) | 6 |
| [1.1 Objetivos](#sec-1-1) | 7 |
| [1.1.1 Objetivo Geral](#sec-1-1-1) | 7 |
| [1.1.2 Objetivos Específicos](#sec-1-1-2) | 7 |
| [1.2 Justificativa](#sec-1-2) | 7 |
| [1.3 Estrutura do Trabalho](#sec-1-3) | 9 |
| [2 REFERENCIAL TEÓRICO](#sec-2) | 10 |
| [2.1 Integração e Entrega Contínuas (CI/CD)](#sec-2-1) | 10 |
| [2.1.1 O Paradigma Tradicional de CI/CD](#sec-2-1-1) | 10 |
| [2.1.2 Automação de Pipelines e Implantação](#sec-2-1-2) | 11 |
| [2.2 O Paradigma MLOps](#sec-2-2) | 12 |
| [2.3 Qualidade de Dados e Alterações de Distribuição](#sec-2-3) | 13 |
| [2.3.1 Data Drift, Label Shift e Concept Drift](#sec-2-3-1) | 14 |
| [2.3.2 Validação Contínua de Dados (Continuous Data Validation – CDV)](#sec-2-3-2) | 14 |
| [2.3.3 Indicadores de Alterações na Distribuição](#sec-2-3-3) | 14 |
| [2.4 Avaliação de Qualidade e Desempenho de Modelos](#sec-2-4) | 15 |
| [2.4.1 Métricas de Desempenho Preditivo](#sec-2-4-1) | 16 |
| [2.4.2 Eficácia das Decisões de Pré-Implantação](#sec-2-4-2) | 17 |
| [2.4.3 Calibração de Limiares e Incerteza Estatística](#sec-2-4-3) | 18 |
| [2.4.4 Eficiência Operacional: Tempo e Consumo de Recursos Computacionais](#sec-2-4-4) | 19 |
| [2.5 Quality Gates Aplicados à Pré-Implantação](#sec-2-5) | 19 |
| [2.6 Trabalhos Relacionados](#sec-2-6) | 20 |
| [3 MATERIAIS E MÉTODOS](#sec-3) | 24 |
| [3.1 Tecnologias Aplicadas](#sec-3-1) | 25 |
| [3.1.1 Classificador CatIss e Modelo RoBERTa](#sec-3-1-1) | 25 |
| [3.1.2 Python e Jupyter Notebook](#sec-3-1-2) | 25 |
| [3.1.3 Bibliotecas de Processamento de Dados e Análise Estatística](#sec-3-1-3) | 25 |
| [3.1.4 GitHub Actions](#sec-3-1-4) | 26 |
| [3.2 Métodos](#sec-3-2) | 26 |
| [3.2.1 Preparação da Base de Dados e Extração](#sec-3-2-1) | 26 |
| [3.2.2 Particionamento dos Dados](#sec-3-2-2) | 27 |
| [3.2.3 Preparação e Otimização do Modelo CatIss](#sec-3-2-3) | 28 |
| [3.2.4 Indução de Cenários Adversos](#sec-3-2-4) | 29 |
| [3.2.5 Desenvolvimento e Execução dos Pipelines](#sec-3-2-5) | 31 |
| [3.2.6 Avaliação da Eficácia e Auditoria Independente](#sec-3-2-6) | 34 |
| [3.2.7 Adequação das Decisões e Análise de Sensibilidade](#sec-3-2-7) | 35 |
| [3.2.8 Avaliação da Eficiência Operacional e Consolidação dos Resultados](#sec-3-2-8) | 36 |
| [REFERÊNCIAS](#referencias) | 39 |

<a id="pdf-7"></a><sup>[PDF 7 · p. 6](../TCC_VITOR_PALADINI.pdf#page=7)</sup>

<a id="sec-1"></a>

## 1 INTRODUÇÃO

A transição de softwares desenvolvidos por paradigmas tradicionais para sistemas baseados em Inteligência Artificial (IA) demonstra o avanço das tecnologias utilizadas no mercado atual. Enquanto os softwares convencionais utilizam processos padronizados contendo etapas de build, testes automatizados, análise estática e deploy para a validação e entrega em pipelines de Continuous Integration / Continuous Delivery (CI/CD), os sistemas baseados em Machine Learning (ML) necessitam de etapas adicionais que não estão inclusas no fluxo convencional. Essas fases incluem desde o pré-processamento dos dados, o treinamento iterativo de modelos e a avaliação das predições até a aplicação de quality gates, o versionamento dos artefatos e, por fim, a implantação (deployment) (Venkatesan; Kumar, 2025).

Aplicações de ML que são desenvolvidas sem mecanismos adequados de validação e monitoramento contínuo estão sujeitas à degradação do desempenho preditivo com o passar do tempo. Essa perda de desempenho pode ocorrer devido a alterações na distribuição dos dados de entrada (data drift), na proporção das classes (label shift) ou no padrão de comportamento dos usuários. Estudos experimentais demonstram que a degradação temporal pode ocorrer tanto de forma gradual quanto abrupta, inclusive após períodos de estabilidade do modelo (Vela et al., 2022). Entretanto, alterações na distribuição dos dados não implicam necessariamente na perda de desempenho preditivo, tornando necessária a avaliação conjunta das características dos dados e da capacidade preditiva do modelo (Rabanser; Günnemann; Lipton, 2019). Se não identificada e tratada adequadamente, essa degradação pode gerar resultados incorretos e comprometer a confiabilidade das predições em ambientes de produção (Bade, 2026).

Considerando essa problemática operacional, os quality gates (ou portões de qualidade) atuam como barreiras automatizadas, previamente definidas segundo critérios técnicos e ajustadas de acordo com as necessidades específicas da equipe de desenvolvimento. O principal intuito desses mecanismos é avaliar a integridade dos dados, as alterações em suas distribuições e as métricas de desempenho do próprio modelo, permitindo a emissão de alertas ou o bloqueio autônomo da progressão de artefatos que não atendam aos critérios obrigatórios de aceitação (Uzunova; Pavlič; Beranič, 2024). Contudo, a inclusão dessas barreiras também pode introduzir custos computacionais adicionais e ocasionar bloqueios indevidos, tornando relevante a investigação da adequação dos critérios empregados e de seus impactos na eficiência operacional dos pipelines.

Para investigar essa dinâmica e mensurar a eficácia dessa abordagem, será utilizado como aplicação experimental um projeto classificador de issues de desenvolvimento, o CatIss, desenvolvido por Izadi (2022). A partir dessa base, será estruturado um pipeline de CI/CD com cinco configurações experimentais, contemplando desde os processos tradicionais de validação até a aplicação individual e combinada de quality gates de dados e desempenho preditivo. O modelo permanecerá fixo após uma etapa preparatória de otimização computacional, e serão introduzidas alterações controladas nos dados para avaliar as decisões de aprovação e bloqueio sob condições adversas. Essas barreiras automatizadas avaliarão a integridade e a distribuição <a id="pdf-8"></a><sup>[PDF 8 · p. 7](../TCC_VITOR_PALADINI.pdf#page=8)</sup> dos dados, além do desempenho preditivo mediante diferentes critérios de aceitação, incluindo a acurácia, o Macro-F1 e a revocação por classe. A adequação das decisões será determinada por meio de uma auditoria independente, enquanto o tempo de execução e o consumo de recursos computacionais serão medidos para caracterizar a eficiência operacional.

<a id="sec-1-1"></a>

### 1.1 Objetivos

Esta seção apresenta o objetivo geral e os objetivos específicos deste trabalho, que guiarão as etapas seguintes da pesquisa.

<a id="sec-1-1-1"></a>

#### 1.1.1 Objetivo Geral

Avaliar experimentalmente a aplicação de quality gates de dados e desempenho preditivo na etapa de pré-implantação de modelos de ML, considerando a adequação das decisões de aprovação e bloqueio e o impacto na eficiência operacional de pipelines de CI/CD.

<a id="sec-1-1-2"></a>

#### 1.1.2 Objetivos Específicos

- a) Implementar um pipeline de CI/CD com diferentes configurações de quality gates, permitindo avaliar a contribuição individual e combinada dos mecanismos de validação.

- b) Simular cenários controlados de falhas de integridade e mudanças na distribuição dos dados, avaliando seus efeitos sobre o desempenho preditivo do modelo.

- c) Investigar a influência dos critérios de aceitação dos quality gates sobre as decisões de aprovação e bloqueio na etapa de pré-implantação.

- d) Avaliar a eficácia dos quality gates na identificação de condições inadequadas para implantação, utilizando critérios independentes de avaliação.

- e) Analisar o impacto da aplicação de quality gates na eficiência operacional do pipeline, considerando o tempo de execução e o consumo de recursos computacionais.

<a id="sec-1-2"></a>

### 1.2 Justificativa

A aplicação de pipelines baseados em paradigmas tradicionais de automação de CI/CD tende a não ser suficiente para atender às necessidades específicas dos sistemas de ML. Nesse contexto, os modelos podem ser aprovados em etapas convencionais de validação de código que não são projetadas para identificar alterações na distribuição dos dados ou perdas de desempenho preditivo antes da implantação (Mahida, 2021). A necessidade de incorporar verificações específicas sobre a qualidade dos dados em sistemas de ML também é evidenciada por <a id="pdf-9"></a><sup>[PDF 9 · p. 8](../TCC_VITOR_PALADINI.pdf#page=9)</sup> Breck et al. (2019), que destacam a importância da validação automatizada dos dados utilizados por esses sistemas.

Como exemplo, considere um sistema responsável pela classificação automática de issues de desenvolvimento em três categorias: bug, melhoria e dúvida. Uma alteração na distribuição dos chamados, caracterizada pelo aumento da proporção de registros pertencentes à classe bug, pode fazer com que o desempenho global do classificador permaneça aparentemente satisfatório, mesmo diante de dificuldades na identificação das classes minoritárias. Nesse cenário, os testes convencionais de código e funcionamento podem ser executados com sucesso, permitindo a aprovação de um modelo cujo desempenho preditivo não atende aos requisitos de qualidade estabelecidos. A inclusão de mecanismos de validação baseados na distribuição dos dados, no Macro-F1 e na revocação por classe permite investigar essas condições antes da implantação, reduzindo a dependência de uma única métrica global de desempenho.

Diante dessa limitação, a análise dos trabalhos relacionados evidencia uma lacuna referente à avaliação experimental da contribuição individual e combinada de mecanismos de validação de dados e desempenho preditivo na etapa de pré-implantação. Embora os estudos analisados apresentem abordagens voltadas à automação de pipelines, à detecção de desvios de distribuição e à aplicação de quality gates, observa-se a oportunidade de investigar conjuntamente a adequação das decisões produzidas por esses mecanismos, a influência de seus critérios de aceitação e os custos computacionais associados. A relevância científica deste trabalho reside na produção de evidências sobre esse cenário, buscando responder a questões fundamentais, como: quais condições adversas são detectadas, quantos bloqueios corretos e incorretos ocorrem, de que maneira os critérios de aceitação influenciam essas decisões, qual é o tempo adicional introduzido na esteira e qual é o consumo de recursos computacionais associado.

Para investigar essa lacuna, a aplicação de quality gates no contexto das práticas de Machine Learning Operations (MLOps) visa contribuir para a avaliação dos dados e do desempenho preditivo antes da progressão para a implantação. A comparação entre diferentes configurações experimentais, associada à utilização de critérios independentes de auditoria, permitirá investigar em quais condições esses mecanismos contribuem para reduzir o risco de aprovações inadequadas e em quais circunstâncias podem ocasionar bloqueios indevidos.

Do ponto de vista prático, empresas e equipes de desenvolvimento podem se beneficiar deste estudo ao utilizarem os resultados como suporte à implementação de pipelines automatizados, nos quais alterações no código, nos dados ou nos modelos podem acionar etapas de build, teste e validação. Com isso, quando os critérios obrigatórios de aceitação não forem atendidos, o sistema poderá emitir alertas de falha e impedir a progressão da entrega, contribuindo para um feedback mais ágil e para o aumento da confiabilidade da implantação (Karamitsos; Albarhami; Apostolopoulos, 2020; Kreuzberger; Kühl; Hirschl, 2023a). A avaliação dos custos computacionais permitirá, adicionalmente, caracterizar os compromissos entre o rigor das validações e a eficiência operacional das esteiras automatizadas.

<a id="pdf-10"></a><sup>[PDF 10 · p. 9](../TCC_VITOR_PALADINI.pdf#page=10)</sup>

<a id="sec-1-3"></a>

### 1.3 Estrutura do Trabalho

Para alcançar os objetivos propostos, este trabalho está estruturado em mais quatro capítulos. Inicialmente, o Capítulo 2 apresenta o referencial teórico que fundamenta a pesquisa, abordando desde os conceitos de Integração e Entrega Contínuas (CI/CD) até a evolução para o paradigma MLOps, os fenômenos de data drift e label shift, as métricas de avaliação e a definição de quality gates, além de discutir os trabalhos relacionados para situar a lacuna científica investigada por este estudo.

Dando continuidade, o Capítulo 3 descreve os materiais e métodos, detalhando a arquitetura do projeto base (CatIss), a preparação e o particionamento dos dados, a otimização computacional do modelo, a construção dos cenários adversos, a definição dos critérios de aceitação (thresholds) e a estrutura das configurações experimentais do pipeline. Também são apresentados os procedimentos de auditoria independente, análise de sensibilidade e avaliação da eficiência operacional. O Capítulo 4 apresenta e discute os resultados obtidos durante os experimentos, enquanto o Capítulo 5 apresenta as considerações finais, as limitações identificadas e as possibilidades de trabalhos futuros.

<a id="pdf-11"></a><sup>[PDF 11 · p. 10](../TCC_VITOR_PALADINI.pdf#page=11)</sup>

<a id="sec-2"></a>

## 2 REFERENCIAL TEÓRICO

A adoção de modelos de IA em aplicações de software introduz desafios de qualidade que envolvem não apenas o código-fonte, mas também os dados e o comportamento preditivo dos modelos. Nesse contexto, este capítulo apresenta os fundamentos da integração e da entrega contínuas, sua relação com o paradigma de MLOps e os mecanismos de validação empregados na pré-implantação. São discutidos os tipos de alterações na distribuição dos dados, os indicadores utilizados para identificá-las, as métricas de desempenho e de adequação das decisões, bem como os procedimentos estatísticos empregados na calibração e na avaliação experimental dos quality gates. Ao final, são analisados os trabalhos relacionados.

<a id="sec-2-1"></a>

### 2.1 Integração e Entrega Contínuas (CI/CD)

A integração e a entrega contínuas constituem práticas de engenharia de software que buscam reduzir o intervalo entre a implementação de uma alteração e sua disponibilização, mediante a automação de atividades de integração, construção, teste e entrega. Essas práticas permitem obter retorno antecipado sobre problemas introduzidos pelas alterações e estabelecer critérios de aprovação antes da disponibilização dos artefatos (Shahin; Babar; Zhu, 2017; Eken et al., 2025).

<a id="sec-2-1-1"></a>

#### 2.1.1 O Paradigma Tradicional de CI/CD

A sigla CI refere-se à Integração Contínua, uma prática de engenharia estruturada em um ciclo de etapas interdependentes, conforme ilustrado na Figura 1. O processo inicia-se com o planejamento (Plano) das funcionalidades a serem desenvolvidas e do prazo operacional. Com os requisitos definidos, a equipe avança para a fase de desenvolvimento (Código), caracterizada pela submissão frequente de código (commits) em um repositório único e compartilhado, seguindo convenções de qualidade de código. Para garantir que essas novas implementações sejam acopladas perfeitamente, a esteira executa construções automatizadas (Build) a cada nova integração (merge) recebida. Por fim, para consolidar esse bloco, ocorre a validação por meio de testes unitários automatizados (Test), uma barreira utilizada para atestar a integridade do código e evitar a introdução de falhas na lógica do sistema (Ugwueze; Chukwunweike, 2025).

A frente de implantação, por sua vez, divide-se em duas abordagens distintas. A Entrega Contínua (Continuous Delivery) mantém o software continuamente preparado para implantação, recebendo uma versão (Release), mas a decisão final de envio ao ambiente de produção pode permanecer manual. Em contrapartida, na Implantação Contínua (Continuous Deployment), toda alteração que seja aprovada nos testes do pipeline é implantada automaticamente. Em seguida, o ciclo entra na etapa de operação, na qual o sistema está no ar e pronto para ser utilizado pelos usuários. Por fim, a etapa de monitoramento perdura enquanto o sistema estiver <a id="pdf-12"></a><sup>[PDF 12 · p. 11](../TCC_VITOR_PALADINI.pdf#page=12)</sup> em funcionamento, para coletar métricas, erros e medir o desempenho em produção (Ugwueze; Chukwunweike, 2025; Ghaleb; Abduljalil; Hassan, 2026).

<a id="figura-1"></a>

**Figura 1 – Diagrama de um ciclo DevOps completo**

![Ciclo CI/CD com plano, código, build, teste, release, deploy, operação e monitoramento.](figuras/figura-1.png)

Fonte: Adaptado de Kodi (2023).

<a id="sec-2-1-2"></a>

#### 2.1.2 Automação de Pipelines e Implantação

A automação de uma esteira de CI/CD pode ser expressa mediante configurações declarativas que especificam os eventos de acionamento, a ordem das atividades, as dependências entre tarefas e os critérios de sucesso. No GitHub Actions, essas configurações são representadas em arquivos YAML Ain’t Markup Language (YAML), que definem os fluxos de trabalho (workflows), as tarefas (jobs) e suas etapas (steps). As tarefas são executadas em ambientes denominados runners; a progressão do fluxo pode depender do resultado de tarefas anteriores, permitindo interromper a entrega diante de falhas e preservar registros para diagnóstico (??Vasikarla, 2025; GitHub, 2023).

Embora uma esteira convencional possa incorporar diferentes verificações de qualidade, testes de funcionamento e conformidade do código não são suficientes, por si sós, para demonstrar a adequação preditiva de um modelo. Uma aplicação de classificação pode carregar corretamente, receber uma entrada e retornar uma categoria válida, mesmo quando suas predições são pouco confiáveis em determinado conjunto de dados. Essa distinção motiva a incorporação de verificações específicas dos dados e do desempenho preditivo às práticas de integração e entrega contínuas (Karlas et al., 2020; Openja et al., 2024).

<a id="pdf-13"></a><sup>[PDF 13 · p. 12](../TCC_VITOR_PALADINI.pdf#page=13)</sup>

<a id="sec-2-2"></a>

### 2.2 O Paradigma MLOps

O termo MLOps refere-se ao conjunto de práticas, processos e ferramentas voltados à operacionalização de sistemas baseados em ML ao longo de seu ciclo de vida. Inspirado nos princípios de DevOps, esse paradigma busca integrar atividades de engenharia de software, engenharia de dados e desenvolvimento de modelos, promovendo automação, rastreabilidade, reprodutibilidade e monitoramento contínuo (Treveil et al., 2020; Alla; Adari, 2021). Em aplicações reais, a adoção de MLOps não se restringe ao treinamento de modelos, abrangendo também a preparação dos dados, a validação dos artefatos gerados, a implantação em produção, o acompanhamento do comportamento do sistema e a retroalimentação do ciclo por meio de novos dados e retreinamentos.

Diferentemente de aplicações tradicionais, sistemas de ML estão sujeitos não apenas a falhas de implementação, mas também a problemas associados à qualidade dos dados, à variabilidade das distribuições de entrada e à degradação do desempenho preditivo ao longo do tempo. Nesse contexto, a simples automação de etapas de integração e entrega contínuas não é suficiente para garantir a qualidade de um sistema inteligente. Torna-se necessário incorporar mecanismos adicionais de validação que verifiquem tanto os dados quanto o comportamento preditivo do modelo antes e depois da implantação. Assim, o paradigma MLOps amplia a noção tradicional de CI/CD, incorporando preocupações específicas relacionadas ao ciclo de vida de modelos de aprendizado de máquina.

A Figura 2 representa o ciclo de vida do MLOps por meio de etapas interligadas. No lado esquerdo do diagrama estão as fases voltadas à construção do modelo: Dados, referente à coleta e organização das informações; Preparação, associada ao tratamento e à adequação desses dados; Treinamento, em que o modelo é ajustado; e Validação, destinada à verificação de seu desempenho. No lado direito encontram-se as fases relacionadas à operacionalização do sistema: Implantação, na qual o modelo é disponibilizado em ambiente de produção; Inferência, correspondente à geração de predições; Monitoramento, voltado ao acompanhamento do comportamento do sistema em uso; e Feedback, responsável por retroalimentar o ciclo com informações para ajustes e melhorias contínuas. Assim, o diagrama evidencia que sistemas de ML demandam um processo contínuo de desenvolvimento, operação, avaliação e adaptação.

<a id="pdf-14"></a><sup>[PDF 14 · p. 13](../TCC_VITOR_PALADINI.pdf#page=14)</sup>

<a id="figura-2"></a>

**Figura 2 – Ciclo de vida do paradigma MLOps**

![Ciclo ML e Ops com dados, preparação, treinamento, validação, implantação, inferência, monitoramento e feedback.](figuras/figura-2.png)

Fonte: Autoria própria (2026).

No ciclo ilustrado, a etapa de validação ocupa papel central, pois funciona como elo entre a construção do modelo e sua disponibilização em operação. É nesse ponto que podem ser aplicados mecanismos de verificação capazes de impedir a progressão de artefatos que não atendam a requisitos mínimos de qualidade. Entre esses mecanismos, destacam-se os quality gates, entendidos como critérios formais de decisão empregados para autorizar, alertar ou bloquear a continuidade do fluxo. Em ambientes de MLOps, tais critérios podem envolver desde verificações de integridade e distribuição dos dados até métricas de desempenho preditivo do modelo.

A rastreabilidade constitui um aspecto relevante do MLOps, estando associada ao versionamento do código, dos conjuntos de dados e dos artefatos preditivos utilizados ao longo do ciclo de vida. O registro dessas informações favorece a reprodutibilidade dos experimentos, a auditabilidade dos processos e a investigação de divergências entre execuções (Kreuzberger; Kühl; Hirschl, 2023b).

<a id="sec-2-3"></a>

### 2.3 Qualidade de Dados e Alterações de Distribuição

Os conjuntos de dados empregados no desenvolvimento de um modelo representam determinadas características da população observada. Quando essas características se modificam, pode ocorrer uma diferença entre a distribuição de referência e aquela observada em outro conjunto, fenômeno denominado dataset shift. Mudanças temporais, diferenças entre domínios e alterações na composição das classes são possíveis fontes desse fenômeno. A presença de uma mudança de distribuição não implica necessariamente perda de desempenho, pois seus efeitos dependem da capacidade de generalização do modelo e da relação entre as características alteradas e a tarefa preditiva (Moreno-torres et al., 2012; Koh et al., 2021; Rabanser; Günnemann; Lipton, 2019).

<a id="pdf-15"></a><sup>[PDF 15 · p. 14](../TCC_VITOR_PALADINI.pdf#page=15)</sup>

<a id="sec-2-3-1"></a>

#### 2.3.1 Data Drift, Label Shift e Concept Drift

O data drift corresponde, em sentido marginal, a uma alteração na distribuição das variáveis de entrada $X$, representada pela Equação 1. Em um classificador textual, essa alteração pode envolver diferenças no vocabulário, na estrutura ou na temática dos documentos. A ocorrência de diferenças textuais pode ou não ser acompanhada de degradação preditiva (Moreno-torres et al., 2012; Rabanser; Günnemann; Lipton, 2019).

<a id="eq-1"></a>

$$
P_{ref}(X) \ne P_{cand}(X)\tag{1}
$$

O label shift, por sua vez, caracteriza-se pela alteração da distribuição marginal dos rótulos $Y$, sob a hipótese de estabilidade da distribuição condicional $P(X\mid Y)$, conforme a Equação 2. A alteração das proporções das classes pode ser produzida por amostragem dentro de cada categoria. Nesse contexto, métricas agregadas podem variar mesmo quando o comportamento condicional do classificador permanece semelhante. Já o concept drift envolve alterações na relação entre entradas e rótulos, expressas por mudanças em $P(Y\mid X)$. Essas categorias não são necessariamente mutuamente exclusivas quando consideradas em sentido marginal: uma mudança nas proporções das classes também pode alterar a distribuição marginal de $X$ (Lipton; Wang; Smola, 2018; Moreno-torres et al., 2012).

<a id="eq-2"></a>

$$
P_{ref}(Y) \ne P_{cand}(Y),\qquad P_{ref}(X\mid Y)=P_{cand}(X\mid Y)\tag{2}
$$

<a id="sec-2-3-2"></a>

#### 2.3.2 Validação Contínua de Dados (Continuous Data Validation – CDV)

A validação contínua de dados compreende verificações de conformidade estrutural e estatística dos conjuntos utilizados em sistemas de ML. As verificações estruturais podem abranger a presença de campos obrigatórios, valores ausentes, tipos de dados, duplicidade de identificadores e conformidade de categorias com um esquema definido. Já as verificações estatísticas investigam diferenças entre as características dos dados candidatos e as de uma referência. A distinção é relevante porque uma violação de esquema pode impedir o processamento ou comprometer a avaliação do modelo, enquanto uma diferença de distribuição pode apenas sinalizar a necessidade de investigação adicional (Breck et al., 2019; Singavarapu, 2025).

<a id="sec-2-3-3"></a>

#### 2.3.3 Indicadores de Alterações na Distribuição

A comparação de distribuições requer uma representação das características investigadas. Em dados textuais, frequências de termos constituem uma representação lexical que permite identificar alterações de vocabulário sem a necessidade de gerar novas representações por um modelo de linguagem. Embora essa representação não capture integralmente as relações <a id="pdf-16"></a><sup>[PDF 16 · p. 15](../TCC_VITOR_PALADINI.pdf#page=16)</sup> semânticas, fornece um indicador interpretável de mudanças nas características marginais do texto. A literatura sobre detecção de desvios investiga diferentes representações e métodos estatísticos, ressaltando a importância de avaliar tanto a capacidade de detectar mudanças quanto suas consequências preditivas (Rabanser; Günnemann; Lipton, 2019).

A Jensen-Shannon Divergence (JSD) (divergência de Jensen-Shannon), definida na Equação 3, quantifica a diferença entre duas distribuições discretas de probabilidade $P$ e $Q$ mediante a média das divergências de Kullback-Leibler em relação à distribuição intermediária $M=(P+Q)/2$. A divergência é simétrica e, utilizando logaritmos na base 2, assume valores entre zero e um. Valores próximos de zero indicam maior similaridade entre as distribuições representadas. A comparação exige um suporte comum de categorias, incluindo a representação dos termos não pertencentes ao vocabulário de referência (Lin, 1991).

<a id="eq-3"></a>

$$
\mathrm{JSD}(P,Q)=\frac{1}{2}D_{KL}(P\Vert M)+\frac{1}{2}D_{KL}(Q\Vert M),\qquad M=\frac{P+Q}{2}\tag{3}
$$

<a id="eq-4"></a>

$$
D_{KL}(P\Vert M)=\sum_{j:p_j>0}p_j\log_2\left(\frac{p_j}{m_j}\right).\tag{4}
$$

Para avaliar alterações nas proporções das classes, pode-se utilizar a Distância de Variação Total (DTV), expressa na Equação 5, em que $p_k$ e $q_k$ representam as probabilidades da categoria $k$ nas distribuições comparadas. A DTV corresponde à metade da soma das diferenças absolutas entre essas probabilidades, variando entre zero e um. Em lotes rotulados, pode ser calculada diretamente a partir das frequências relativas das categorias. Sua aplicação quantifica a mudança marginal dos rótulos, mas não comprova, isoladamente, a estabilidade da distribuição condicional requerida pela definição estrita de label shift (Lin, 1991; Lipton; Wang; Smola, 2018).

<a id="eq-5"></a>

$$
\mathrm{DTV}(P,Q)=\frac{1}{2}\sum_{k=1}^{K}|p_k-q_k|\tag{5}
$$

<a id="sec-2-4"></a>

### 2.4 Avaliação de Qualidade e Desempenho de Modelos

A avaliação da qualidade de sistemas baseados em ML compreende diferentes dimensões que vão além do desempenho preditivo do modelo. No contexto de pipelines automatizados, torna-se necessário considerar também a adequação das decisões produzidas pelos mecanismos de validação, a definição dos critérios de aceitação e os custos computacionais associados à execução dessas verificações. Dessa forma, esta seção apresenta as métricas de desempenho preditivo, os indicadores de eficácia das decisões de pré-implantação, os fundamentos estatísticos utilizados na calibração dos limiares e os aspectos relacionados à eficiência operacional dos pipelines.

<a id="pdf-17"></a><sup>[PDF 17 · p. 16](../TCC_VITOR_PALADINI.pdf#page=17)</sup>

<a id="sec-2-4-1"></a>

#### 2.4.1 Métricas de Desempenho Preditivo

A matriz de confusão relaciona os rótulos verdadeiros às classes previstas pelo modelo, permitindo identificar acertos e erros de classificação. Para cada classe $k$, em uma interpretação um-contra-todos, o verdadeiro positivo ($VP_k$) representa uma ocorrência corretamente atribuída à classe; o falso positivo ($FP_k$), uma ocorrência de outra classe atribuída a $k$; o falso negativo ($FN_k$), uma ocorrência da classe $k$ atribuída a outra categoria; e o verdadeiro negativo ($VN_k$), uma ocorrência de outra classe não atribuída a $k$. Em problemas multiclasse de rótulo único, a acurácia global corresponde à proporção de classificações corretas, enquanto precisão e revocação podem ser calculadas individualmente para cada categoria (Tharwat, 2020).

As principais métricas derivadas dessas análises incluem:

- A Acurácia (Accuracy) mede a proporção geral das previsões corretas do modelo em relação ao total de instâncias avaliadas, conforme demonstrado na Equação 6.

<a id="eq-6"></a>

$$
Accuracy=\frac{VP+VN}{VP+VN+FP+FN}\tag{6}
$$

- A Precisão (Precision) avalia a confiabilidade das predições positivas. O seu cálculo divide o número de instâncias corretamente identificadas pelo total de amostras que o algoritmo rotulou com a classe específica, como expresso na Equação 7.

<a id="eq-7"></a>

$$
Precision=\frac{VP}{VP+FP}\tag{7}
$$

- A Revocação (Recall) representa a capacidade de rastreio, calculada dividindo as predições corretas daquela classe pelo total de instâncias reais que pertenciam a ela no dataset, conforme expresso na Equação 8.

<a id="eq-8"></a>

$$
Recall=\frac{VP}{VP+FN}\tag{8}
$$

- O F1-score sintetiza a Precisão e a Revocação por meio da sua média harmônica, podendo ser utilizado como um dos critérios para aceitação de desempenho do modelo no escopo de um Quality Gate, conforme ilustrado na Equação 9.

<a id="eq-9"></a>

$$
F1\text{-}score=2\times\frac{Precision\times Recall}{Precision+Recall}\tag{9}
$$

O Macro-F1, definido na Equação 10, corresponde à média aritmética dos valores de F1 de cada classe, atribuindo-lhes o mesmo peso na agregação. A acurácia pode ser influenciada pela predominância das classes mais frequentes, enquanto a combinação de Macro-F1 e revocação por classe permite observar o desempenho agregado e possíveis perdas concentradas <a id="pdf-18"></a><sup>[PDF 18 · p. 17](../TCC_VITOR_PALADINI.pdf#page=18)</sup> em uma categoria. Entretanto, o Macro-F1 não é invariável a mudanças nas proporções das classes, uma vez que a precisão também depende de sua composição. Assim, alterações dessas métricas devem ser interpretadas em conjunto com a distribuição dos dados (Tharwat, 2020; Lipton; Wang; Smola, 2018).

<a id="eq-10"></a>

$$
\text{Macro-F1}=\frac{1}{K}\sum_{k=1}^{K}F1_k\tag{10}
$$

<a id="sec-2-4-2"></a>

#### 2.4.2 Eficácia das Decisões de Pré-Implantação

A avaliação de mecanismos de validação exige distinguir os erros de classificação de registros individuais dos erros associados às decisões de implantação. Quando a unidade de análise é um lote candidato, pode-se considerar o bloqueio como decisão positiva e a inadequação do lote, determinada por uma referência independente, como condição positiva.

A matriz de confusão operacional relaciona essas duas dimensões: o verdadeiro positivo (VP) corresponde ao bloqueio correto, o verdadeiro negativo (VN) à aprovação correta, o falso positivo (FP) ao bloqueio indevido e o falso negativo (FN) à aprovação indevida. A partir dessa matriz, podem ser obtidos indicadores que expressam diferentes aspectos da eficácia das decisões (Tharwat, 2020; Fawcett, 2006). A Figura 3 ilustra a relação entre as decisões do pipeline e as condições determinadas pela auditoria independente.

<a id="figura-3"></a>

**Figura 3 – Matriz de confusão operacional**

![Bloqueio de lote inadequado ou adequado corresponde a VP ou FP. Aprovação de lote inadequado ou adequado corresponde a FN ou VN.](figuras/figura-3.png)

Fonte: Autoria própria (2026).

A sensibilidade, definida na Equação 11, representa a proporção de lotes inadequados corretamente bloqueados pelos mecanismos de validação.

<a id="eq-11"></a>

$$
\text{Sensibilidade}=\frac{VP}{VP+FN}\tag{11}
$$

<a id="pdf-19"></a><sup>[PDF 19 · p. 18](../TCC_VITOR_PALADINI.pdf#page=19)</sup>

A especificidade, apresentada na Equação 12, representa a proporção de lotes adequados corretamente aprovados.

<a id="eq-12"></a>

$$
\text{Especificidade}=\frac{VN}{VN+FP}\tag{12}
$$

A precisão dos bloqueios, definida na Equação 13, expressa a proporção de bloqueios realizados que correspondem efetivamente a condições inadequadas para implantação.

<a id="eq-13"></a>

$$
\text{Precisão}_{\text{bloqueios}}=\frac{VP}{VP+FP}\tag{13}
$$

Por fim, a taxa de aprovações indevidas, apresentada na Equação 14, corresponde ao complemento da sensibilidade e representa a proporção de lotes inadequados que foram incorretamente aprovados.

<a id="eq-14"></a>

$$
\text{Taxa}_{AI}=\frac{FN}{VP+FN}\tag{14}
$$

Esses indicadores permitem caracterizar tanto a capacidade dos mecanismos de identificar condições inadequadas quanto a ocorrência de bloqueios indevidos. Sua interpretação deve considerar os respectivos denominadores, a composição dos lotes avaliados e a eventual existência de decisões ou condições não avaliáveis. Quando o denominador de um indicador for igual a zero, seu valor será considerado indefinido.

<a id="sec-2-4-3"></a>

#### 2.4.3 Calibração de Limiares e Incerteza Estatística

Os limiares de aceitação estabelecem as fronteiras de decisão dos mecanismos de validação. Sua calibração pode utilizar a distribuição empírica dos indicadores em condições de referência, permitindo escolher quantis inferiores para métricas cujo aumento representa melhoria e quantis superiores para medidas de desvio. A utilização de conjuntos separados para calibração e avaliação final busca reduzir o viés decorrente da escolha de critérios com base nos próprios resultados avaliados, princípio relacionado à separação entre seleção e avaliação discutida por Cawley e Talbot (2010). Quando múltiplas métricas são verificadas simultaneamente, a divisão do nível nominal de erro entre as verificações, pelo princípio de Bonferroni, constitui uma forma conservadora de limitar a probabilidade conjunta de ultrapassagens sob as premissas de calibração, sem exigir independência entre as métricas.

A análise de sensibilidade consiste em variar critérios de decisão e observar as consequências sobre as aprovações e os bloqueios, permitindo caracterizar o compromisso entre a detecção de condições inadequadas e a ocorrência de bloqueios indevidos (Fawcett, 2006). A avaliação da adequação preditiva, por sua vez, pode considerar uma margem de diferença operacionalmente relevante, estabelecida antes dos experimentos. A utilização de intervalos de confiança permite distinguir resultados que sustentam a adequação, a inadequação ou a insuficiência de evidências em relação à margem proposta. O método de bootstrap, baseado na <a id="pdf-20"></a><sup>[PDF 20 · p. 19](../TCC_VITOR_PALADINI.pdf#page=20)</sup> reamostragem dos dados observados, oferece uma alternativa para estimar a incerteza de métricas sem depender diretamente de uma distribuição paramétrica para a estatística de interesse (Lakens, 2017; Efron; Tibshirani, 1993). A precisão dessas estimativas depende da composição e do tamanho das amostras e das hipóteses de reamostragem.

<a id="sec-2-4-4"></a>

#### 2.4.4 Eficiência Operacional: Tempo e Consumo de Recursos Computacionais

A incorporação de validações adicionais pode aumentar o tempo de processamento e o consumo de recursos computacionais de uma esteira. O overhead temporal corresponde à diferença de duração entre uma configuração de referência e outra que inclui mecanismos adicionais, sob condições comparáveis. A magnitude dessa diferença pode variar conforme o tamanho do lote, a complexidade da inferência, a preparação do ambiente e a possibilidade de encerramento antecipado da execução. Além da duração total e das etapas, o tempo de processamento da Central Processing Unit (CPU) e o pico de utilização de memória constituem indicadores úteis para caracterizar o custo operacional, sem exigir sua conversão monetária (Treveil et al., 2020; GitHub, 2023; Kreuzberger; Kühl; Hirschl, 2023a).

A otimização da inferência pode envolver a transformação do grafo computacional e a quantização de operações compatíveis, reduzindo a precisão numérica empregada no processamento. Em modelos da arquitetura Transformer, o ONNX Runtime, voltado à execução de modelos no formato Open Neural Network Exchange (ONNX), disponibiliza mecanismos de otimização de grafos e quantização dinâmica; os ganhos dependem das operações, do suporte do processador e das condições de execução, e devem ser avaliados juntamente com possíveis alterações no desempenho preditivo (ONNX Runtime Quantization, [s.d.]; ONNX Runtime Transformers, [s.d.]). Em comparações de mecanismos de validação, a versão de inferência deve permanecer constante para que diferenças de implementação do modelo não se confundam com os custos associados aos mecanismos investigados.

<a id="sec-2-5"></a>

### 2.5 Quality Gates Aplicados à Pré-Implantação

Os quality gates são pontos de controle que confrontam resultados de verificações com critérios de aceitação previamente estabelecidos, determinando se um artefato pode progredir para uma etapa posterior. Esses mecanismos podem abranger diferentes objetos de avaliação, como conformidade do código, integridade dos dados, alterações de distribuição e desempenho preditivo. Sua função não se restringe à execução de testes: o resultado precisa ser interpretado segundo uma política de decisão, registrado e associado à autorização ou à interrupção da entrega (Treveil et al., 2020; Kreuzberger; Kühl; Hirschl, 2023a).

Quanto à consequência operacional, distinguem-se mecanismos bloqueantes, que impedem a progressão quando um requisito obrigatório não é atendido, e mecanismos de alerta, que registram uma anomalia sem impedir necessariamente a entrega. Uma aprovação indica o atendimento dos critérios obrigatórios, enquanto uma falha técnica indica que uma verificação <a id="pdf-21"></a><sup>[PDF 21 · p. 20](../TCC_VITOR_PALADINI.pdf#page=21)</sup> não pôde ser concluída e deve ser diferenciada de uma reprovação deliberada. Quanto ao objeto de avaliação, um gate de integridade verifica a conformidade dos registros; um indicador de distribuição sinaliza diferenças em relação a uma referência; e um gate preditivo avalia as predições sobre dados rotulados. A utilização combinada desses mecanismos permite investigar dimensões distintas da qualidade, sem pressupor que um único indicador seja suficiente para estabelecer a adequação de um modelo (Breck et al., 2019; Rabanser; Günnemann; Lipton, 2019; Singavarapu, 2025).

Existem ferramentas que operacionalizam diferentes modalidades dessas verificações. O SonarQube permite estabelecer critérios de qualidade do código, como limites relacionados à cobertura de testes e a problemas identificados pela análise estática; o Great Expectations permite expressar requisitos de qualidade dos dados mediante expectativas verificáveis; e o TensorFlow Data Validation (TFDV) fornece mecanismos de análise estatística, validação de esquemas e detecção de alterações de distribuição (SonarSource, [s.d.]; Great Expectations, [s.d.]; TensorFlow, 2021). Essas ferramentas exemplificam possibilidades de implementação dos conceitos, não implicando a necessidade de incorporar todas elas a uma mesma esteira.

<a id="sec-2-6"></a>

### 2.6 Trabalhos Relacionados

O estudo experimental de Ishikawa e Yoshioka (2019) baseia-se em um questionário aplicado a 278 profissionais da indústria com o intuito de identificar os principais desafios práticos na engenharia de sistemas de ML. Os autores buscam compreender como as características únicas da IA impactam o ciclo de desenvolvimento tradicional de software. Conclui-se que as maiores dificuldades enfrentadas pelas equipes de engenharia estão na tomada de decisão com os clientes e, de forma ainda mais crítica, nas etapas de Testes e Garantia de Qualidade (QA). A pesquisa evidencia que as abordagens convencionais de teste apresentam limitações devido à ausência de critérios determinísticos de validação, à imprevisibilidade do comportamento diante de dados não testados e à imperfeição inerente aos modelos. Dessa forma, o trabalho indica a necessidade de novas disciplinas empíricas, fornecendo suporte para a implementação de quality gates. Contudo, o estudo limita-se a um diagnóstico do cenário industrial. O diagnóstico contribui para justificar a investigação experimental dessas barreiras. Aprofundando essa transição para a automação, Garg et al. (2021) realizam uma análise teórica detalhada sobre as abordagens voltadas ao MLOps, evidenciando suas divergências em relação ao DevOps tradicional. Os autores sintetizam referenciais da literatura para descrever níveis de maturidade (de 0 a 2) para a automação de pipelines de IA, em que: no Nível 0, o processo é inteiramente manual; no Nível 1, há retreinamento automático e previsão contínua; e, no Nível 2, as esteiras de CI/CD operam de forma altamente automatizada em produção. A pesquisa também investiga tecnologias para o escalonamento de projetos, como conteinerização (Docker), orquestração (Kubernetes) e plataformas especializadas, destacando a adoção do GitOps. Embora forneça um forte embasamento arquitetural, o trabalho possui caráter teórico. Esta pesquisa utiliza essa base conceitual, mas se distancia ao aplicar e mensurar essas esteiras experimentalmente.

<a id="pdf-22"></a><sup>[PDF 22 · p. 21](../TCC_VITOR_PALADINI.pdf#page=22)</sup>

Mudando o foco para aplicações práticas na engenharia de software, a pesquisa de Izadi (2022) propõe a implementação de um classificador automático de issues de desenvolvimento chamado CatIss, construído com base no modelo pré-treinado RoBERTa, derivado da arquitetura Transformer. A ferramenta categoriza os chamados em três classes principais: bug, solicitação de melhoria/funcionalidade e dúvida. Metodologicamente, após uma etapa de limpeza, o modelo passa por um ajuste fino (fine-tuning). A avaliação, realizada com cerca de 80 mil relatos extraídos do GitHub, apresentou um F1-score de 87,2% (média micro). Dada a relevância e a robustez da ferramenta, o presente trabalho adotará o projeto CatIss como a aplicação experimental base para a implementação e a avaliação prática dos quality gates propostos. Seguindo essa mesma linha de otimização de chamados, o trabalho de Bharadwaj e Kadam (2023) apresenta uma solução complementar para facilitar a abertura e triagem de issues no GitHub. Os autores conduziram experimentos com modelos de linguagem da família BERT, aplicando um pré-processamento para remover elementos não naturais. Em seguida, implementaram uma rede neural que combina representações de texto (embeddings) com características extraídas manualmente. Na classificação final, o modelo RoBERTa obteve o melhor desempenho, alcançando um F1-Score global de 0,8653. Ambos os estudos (Izadi e Bharadwaj) fornecem evidências de que a categorização de issues é viável, contudo, esses estudos fornecem uma aplicação de referência para investigar mecanismos de validação, em vez de propor novos classificadores.

Expandindo a visão sobre as arquiteturas de entrega, o estudo de Faubel, Schmid e Eichelberger (2023) investiga os desafios da aplicação do MLOps em ambientes de produção complexos. Por meio de uma revisão sistemática da literatura, os autores estruturam um modelo de ciclo de vida focado em Integração Contínua (CI), Implantação Contínua (CD) e Treinamento Contínuo (CT). A pesquisa ressalta que, como os dados do mundo real mudam constantemente, os modelos em produção podem sofrer degradação temporal. Para mitigar esse problema, o artigo enfatiza a necessidade do monitoramento contínuo das métricas do modelo e demonstra que limites de desempenho (thresholds) podem atuar como gatilhos automatizados para o retreinamento. O trabalho fornece suporte teórico para a definição de limites operacionais. Porém, por ser uma revisão sistemática, não mensura o overhead gerado na prática. Este trabalho complementa essa visão avaliando o impacto dessas validações no tempo do pipeline. Com um direcionamento mais voltado à governança, Helmer et al. (2024) focam na coleta de resultados ao traduzir um catálogo de auditoria de IA de um sistema de assistência médica. Os autores transformam esses requisitos em registros de decisão (decision records) que fundamentam os quality gates dentro do processo de MLOps. Dessa forma, busca-se guiar as equipes nas decisões sobre confiabilidade e assegurar a rastreabilidade dessas escolhas para auditorias futuras. Entretanto, o estudo restringe-se à rastreabilidade documental, dimensão que este trabalho busca complementar ao automatizar decisões de bloqueio baseadas na integridade dos dados e no desempenho preditivo.

Avançando na automatização dessas barreiras, Singavarapu (2025) explora a implementação de quality gates focados na ingestão de dados para otimizar pipelines de treinamento de <a id="pdf-23"></a><sup>[PDF 23 · p. 22](../TCC_VITOR_PALADINI.pdf#page=23)</sup> IA. Metodologicamente, o autor constrói um sistema automatizado que substitui validações manuais ineficientes ao aplicar regras estritas de verificação de qualidade, avaliando anomalias, conformidade de esquemas (schemas), valores ausentes e inconsistências estatísticas antes de permitir o avanço do fluxo. Os resultados, avaliados em conjuntos de código aberto, revelam que a automação reduz o tempo de validação de cinco horas para menos de uma hora, com melhorias de precisão e redução de erros relatadas pelo autor. Embora demonstre a utilidade do conceito, a pesquisa atua apenas sobre os dados de entrada. O trabalho proposto diferencia-se ao combinar verificações de integridade e distribuição dos dados com a avaliação do desempenho preditivo na pré-implantação, comparando as decisões e o custo de diferentes configurações, com verificações funcionais comuns. Sob a visão da evolução dessas práticas, Nellutla (2026) avalia um pipeline contendo a Continuous Data Validation (CDV) e a observabilidade em um ambiente controlado utilizando Kubernetes e GitOps. Para conduzir os testes, o autor gerou datasets sintéticos com o intuito de simular desvios controlados, valores faltantes e inconsistências temporais, comparando o desempenho de esteiras convencionais contra aquelas equipadas com a validação e a observabilidade de Service Level Objectives (SLO). Conclui-se que a aplicação desse paradigma melhora substancialmente a estabilidade de sistemas de ML. A pesquisa, contudo, é validada estritamente em dados sintéticos; este trabalho busca contribuir com uma avaliação sobre dados textuais reais submetidos a alterações controladas.

Com um direcionamento focado na mitigação da degradação temporal, o estudo de Heriyani e Merlina (2026) apresenta um pipeline de MLOps integrado que combina monitoramento contínuo, detecção de desvios e retreinamento adaptativo em ambientes de produção. Utilizando um dataset de sensores organizado em lotes temporais para simular o fluxo de dados do mundo real, os autores quantificaram o data drift empregando métricas estatísticas, como o Índice de Estabilidade Populacional (PSI) e a Divergência de Kullback-Leibler (KL). Esses índices serviram como critérios de decisão (thresholds) para acionar a atualização dos modelos. A arquitetura orientada a eventos manteve a estabilidade preditiva e otimizou a eficiência operacional. O estudo apresenta resultados favoráveis à adoção de gatilhos automatizados de validação, no entanto, não contabiliza o consumo de recursos computacionais e o tempo adicionado ao processo de CI/CD, métricas que serão centrais nesta pesquisa. Por fim, consolidando a importância da confiabilidade em produção, a arquitetura de Kataria, Kumar e Meruga (2026) propõe um sistema MLOps para monitorar sensores da Internet das Coisas (IoT), visando reduzir alarmes falsos e evitar a degradação temporal. Para isso, foram criados quality gates em tempo real que barram imediatamente dados inconsistentes. Utilizando uma abordagem com múltiplos modelos, o projeto alcançou alta precisão e baixa latência. Esse trabalho reforça a relevância do uso de barreiras automatizadas. Diferentemente de Kataria, que foca no domínio físico de IoT, este trabalho adapta essa mesma arquitetura de testes preventivos para o universo de desenvolvimento de software.

Os estudos de Rabanser, Günnemann e Lipton (2019) e Koh et al. (2021) complementam essa discussão ao investigar alterações de distribuição com diferentes intensidades e conjuntos de dados que representam mudanças reais de domínio e período. A distinção entre detectar <a id="pdf-24"></a><sup>[PDF 24 · p. 23](../TCC_VITOR_PALADINI.pdf#page=24)</sup> uma mudança e avaliar sua consequência preditiva é especialmente relevante para mecanismos de pré-implantação. Lipton, Wang e Smola (2018), por sua vez, apresentam fundamentos para a identificação de alterações na distribuição dos rótulos, sob hipóteses específicas de estabilidade condicional. Esses trabalhos apoiam a construção de cenários controlados e a interpretação dos indicadores, sem estabelecer, por si sós, os critérios de aceitação de uma esteira de entrega.

Em síntese, os trabalhos analisados fornecem fundamentos para a validação dos dados, a avaliação de modelos, a detecção de desvios e a automação de processos. No conjunto da literatura examinada, identifica-se uma oportunidade de investigação experimental da contribuição individual e combinada de mecanismos de validação na pré-implantação de um classificador textual, considerando a adequação das decisões, a sensibilidade aos limiares e os custos operacionais. O Quadro 1 sintetiza as dimensões abordadas nos estudos, em que a indicação de MLOps representa o contexto de práticas discutidas, e não necessariamente a implementação integral de seu ciclo de vida.

<a id="quadro-1"></a>

**Quadro 1 – Dimensões abordadas nos trabalhos relacionados e na proposta**

| Trabalho | MLOps | Gates | Dados | Modelo | Drift | Issues | Tempo |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Ishikawa e Yoshioka (2019) | Não | Não | Não | Sim | Não | Não | Não |
| Garg et al. (2021) | Sim | Não | Não | Sim | Não | Não | Não |
| Izadi (2022) | Não | Não | Sim | Sim | Não | Sim | Não |
| Bharadwaj e Kadam (2023) | Não | Não | Sim | Sim | Não | Sim | Não |
| Faubel, Schmid e Eichelberger (2023) | Sim | Sim | Sim | Sim | Sim | Não | Não |
| Helmer et al. (2024) | Sim | Sim | Não | Sim | Não | Não | Não |
| Singavarapu (2025) | Sim | Sim | Sim | Não | Não | Não | Sim |
| Nellutla (2026) | Sim | Sim | Sim | Não | Sim | Não | Não |
| Heriyani e Merlina (2026) | Sim | Sim | Sim | Sim | Sim | Não | Não |
| Kataria, Kumar e Meruga (2026) | Sim | Sim | Sim | Sim | Sim | Não | Não |
| Rabanser, Günnemann e Lipton (2019) | Não | Não | Sim | Sim | Sim | Não | – |
| Koh et al. (2021) | Não | Não | Sim | Sim | Sim | Não | – |
| Lipton, Wang e Smola (2018) | Não | Não | Sim | Sim | Sim | Não | – |
| Proposta | Sim | Sim | Sim | Sim | Sim | Sim | Sim |

Fonte: Autoria própria (2026).

No quadro, a coluna Tempo refere-se à avaliação do custo temporal de validações ou esteiras, e o símbolo “–” indica dimensão não avaliada nesta comparação. A classificação sintetiza a leitura dos trabalhos relacionados, não constituindo evidência de ausência de pesquisas sobre essas dimensões fora do conjunto examinado.

<a id="pdf-25"></a><sup>[PDF 25 · p. 24](../TCC_VITOR_PALADINI.pdf#page=25)</sup>

<a id="sec-3"></a>

## 3 MATERIAIS E MÉTODOS

Este capítulo descreve a avaliação experimental dos quality gates de dados e desempenho preditivo aplicados à pré-implantação do classificador de issues CatIss. A metodologia será estruturada em um pipeline de CI/CD com cinco configurações, permitindo comparar a contribuição dos mecanismos de validação separadamente e em conjunto. A investigação compreenderá dois experimentos complementares: o primeiro avaliará a eficácia das decisões sob condições controladas de qualidade e distribuição dos dados; o segundo caracterizará o custo operacional das configurações em função do tamanho dos lotes. A Figura 4 sintetiza a organização metodológica, desde a preparação da base até a análise dos resultados.

<a id="figura-4"></a>

**Figura 4 – Etapas Metodológicas**

![Oito etapas de 3.2.1 a 3.2.8, da base à consolidação. Inclui piloto FP32, ONNX FP32 e INT8, 30 pares, 150 decisões, três níveis e 75 execuções.](figuras/figura-4.png)

Fonte: Autoria própria (2026).

<a id="pdf-26"></a><sup>[PDF 26 · p. 25](../TCC_VITOR_PALADINI.pdf#page=26)</sup>

<a id="sec-3-1"></a>

### 3.1 Tecnologias Aplicadas

As tecnologias selecionadas permitem a execução de inferências com o modelo fixo, a construção de lotes experimentais, a implementação das regras de validação e a coleta automatizada de indicadores preditivos e operacionais.

<a id="sec-3-1-1"></a>

#### 3.1.1 Classificador CatIss e Modelo RoBERTa

O CatIss, desenvolvido por Izadi (2022), é um classificador de issues de desenvolvimento baseado no modelo RoBERTa (Robustly Optimized BERT Pretraining Approach), derivado da arquitetura Transformer. O modelo foi ajustado para a classificação de registros nas categorias bug, melhoria e dúvida. Será utilizado o artefato pré-treinado disponibilizado pelo projeto, sem treinamento adicional, para manter o comportamento do classificador como variável controlada e concentrar a investigação nos mecanismos de validação.

<a id="sec-3-1-2"></a>

#### 3.1.2 Python e Jupyter Notebook

A linguagem Python será utilizada na preparação da base, na implementação das regras de validação, na execução das inferências e na análise dos resultados. O Jupyter Notebook apoiará a exploração inicial dos dados e a análise das métricas, enquanto as rotinas executadas no pipeline serão organizadas em módulos e scripts independentes do ambiente interativo. A inferência será realizada em CPU. Para viabilizar o processamento dos lotes, serão avaliadas, em ensaio-piloto, a implementação original e alternativas de execução com o ONNX Runtime, incluindo quantização dinâmica. A versão do Python, as dependências, a configuração do tokenizador, o tamanho máximo das entradas, o tamanho dos lotes de inferência, o número de threads e a identificação do artefato serão registrados. O procedimento de seleção e congelamento do artefato é descrito na seção de métodos.

<a id="sec-3-1-3"></a>

#### 3.1.3 Bibliotecas de Processamento de Dados e Análise Estatística

As bibliotecas Pandas, NumPy, SciPy e Scikit-learn serão utilizadas no processamento dos dados, na construção dos cenários experimentais e na avaliação do desempenho preditivo do modelo. O Pandas será empregado na organização dos registros, na verificação da integridade dos dados e na consolidação dos indicadores experimentais, enquanto o NumPy e o SciPy darão suporte às operações numéricas e estatísticas, incluindo amostragem, cálculo de quantis, reamostragens, intervalos de confiança, divergência de Jensen-Shannon e distância de variação total. Por sua vez, o Scikit-learn será utilizado no particionamento estratificado da base, na construção da representação lexical e no cálculo das métricas de classificação, incluindo acurácia, precisão, revocação, F1 por classe, Macro-F1 e matriz de confusão.

<a id="pdf-27"></a><sup>[PDF 27 · p. 26](../TCC_VITOR_PALADINI.pdf#page=27)</sup>

Para preservar a independência experimental, o vocabulário da representação lexical será definido exclusivamente a partir dos dados de referência. As métricas exigidas por cada configuração serão calculadas durante a execução dos mecanismos habilitados, enquanto os indicadores complementares serão obtidos fora da medição operacional, evitando interferências na avaliação da eficiência dos pipelines.

<a id="sec-3-1-4"></a>

#### 3.1.4 GitHub Actions

O GitHub Actions será utilizado para automatizar as etapas de execução do pipeline, definidas em arquivos YAML. A configuração experimental será recebida como parâmetro do fluxo de trabalho, permitindo habilitar ou desabilitar os mecanismos de validação sem modificar as etapas compartilhadas. Os runners hospedados executarão as verificações em ambientes equivalentes, com políticas comuns de instalação e cache. A decisão de implantação será representada pela disponibilização do artefato aprovado em ambiente experimental, sem necessidade de operar um serviço em produção; os resultados das verificações, estados de execução e medições serão preservados como artefatos do fluxo de trabalho.

<a id="sec-3-2"></a>

### 3.2 Métodos

A pesquisa adotará um desenho experimental controlado, utilizando o mesmo classificador, as mesmas regras de preparação dos dados e cinco configurações de validação. Os fatores investigados serão os mecanismos habilitados, a condição dos dados e, no experimento operacional, o tamanho do lote. A eficácia será avaliada mediante comparação das decisões com critérios de auditoria previamente estabelecidos, enquanto a eficiência será caracterizada por medições de duração e consumo de recursos. O modelo, o código, as sementes e os parâmetros serão fixados antes dos testes finais; os lotes de auditoria não serão empregados no ajuste dos critérios de decisão.

<a id="sec-3-2-1"></a>

#### 3.2.1 Preparação da Base de Dados e Extração

A base disponibilizada para a pesquisa é proveniente do projeto CatIss (Izadi, 2022), contendo 80.518 registros de issues extraídas do GitHub, disponibilizados no arquivo `test_clean_concat_200.csv`. Os registros estão organizados nas colunas text e labels, correspondentes à representação textual e ao rótulo de classificação. A representação contempla data de criação, associação do autor, repositório de origem, título e corpo da issue. A análise exploratória identificou 37.817 repositórios distintos e registros compreendidos entre 2007 e 2021. O mapeamento das classes seguirá a codificação original do projeto, a ser conferida também no artefato e nos scripts utilizados para a inferência.

<a id="pdf-28"></a><sup>[PDF 28 · p. 27](../TCC_VITOR_PALADINI.pdf#page=28)</sup>

A preparação da base compreenderá a identificação de valores ausentes, textos vazios, rótulos inválidos, duplicatas e inconsistências entre rótulos. A análise inicial identificou 159 ocorrências integralmente duplicadas excedentes e 137 textos distintos associados a rótulos conflitantes. A exclusão dos grupos com rótulos conflitantes e a manutenção de apenas uma ocorrência de cada registro restante resultarão em 80.084 registros. A distribuição resultante será de 40.109 registros da classe 0, 33.036 da classe 1 e 6.939 da classe 2. O tratamento preservará o pré-processamento original das entradas fornecidas ao modelo; os campos temporais e de repositório serão extraídos separadamente para caracterização experimental. A origem da partição de teste e, quando possível, a ausência de sobreposição com os dados de treinamento serão verificadas; a impossibilidade de confirmar essa separação será registrada como ameaça à validade. Serão armazenados a versão consolidada da base, a identificação de cada registro, a assinatura digital dos arquivos e o relatório das operações de limpeza.

<a id="sec-3-2-2"></a>

#### 3.2.2 Particionamento dos Dados

O particionamento não será destinado ao treinamento do modelo, mas à caracterização da referência, à calibração dos critérios de aceitação e à avaliação experimental. A separação dos conjuntos utilizados para definir critérios e para avaliar seus resultados busca reduzir vieses de seleção, princípio discutido por Cawley e Talbot (2010). A base consolidada será dividida em três partições mutuamente exclusivas: 30% para referência e calibração, 30% para validação experimental e 40% para auditoria independente. A primeira partição será subdividida em três conjuntos disjuntos, correspondentes a 5% da base consolidada para o ensaio-piloto de inferência, 12,5% para a caracterização do baseline e 12,5% para a calibração dos limiares. Essa alocação mantém a divisão geral de 30/30/40 e permite a calibração com amostras de até 6.000 registros, condicionada às contagens finais. A maior proporção reservada à auditoria decorre da necessidade de construir lotes maiores, com a finalidade de reduzir a incerteza das estimativas, preservando registros suficientes para as demais etapas.

Os percentuais constituem escolhas de planejamento, e não proporções prescritas pela literatura. A Figura 5 apresenta a estrutura de particionamento da base consolidada e suas respectivas subdivisões.

O particionamento será realizado mediante amostragem aleatória estratificada por classe e período, utilizando dois grupos temporais: registros anteriores a 2021 e registros de 2021. Essa estratégia visa preservar aproximadamente a composição temporal e as proporções de classes entre as partições, evitando que um recorte exclusivamente cronológico produza diferenças sistemáticas antes da indução dos cenários. A relevância de mudanças temporais como fonte de alterações de distribuição é discutida por Koh et al. (2021). Será utilizada a semente 42 nas divisões, e as contagens, os identificadores e as distribuições resultantes serão documentados. A ausência de sobreposição entre as partições será verificada pelos identificadores e pelos textos consolidados; a eventual presença de registros de um mesmo repositório em partições distintas será reconhecida como limitação para generalização a repositórios não observados.

<a id="pdf-29"></a><sup>[PDF 29 · p. 28](../TCC_VITOR_PALADINI.pdf#page=29)</sup>

<a id="figura-5"></a>

**Figura 5 – Particionamento da base de dados experimental**

![Base estratificada por classe e período. Referência e calibração 30% (piloto 5%, baseline 12,5%, calibração 12,5%), validação 30% e auditoria 40%.](figuras/figura-5.png)

Fonte: Autoria própria (2026).

Os lotes de validação serão compartilhados pelas cinco configurações experimentais, enquanto a auditoria utilizará registros distintos submetidos a condições equivalentes. Os rótulos verdadeiros serão utilizados na organização dos lotes, na verificação da distribuição das classes e no cálculo das métricas, sem serem fornecidos como entrada ao classificador. A avaliação representa, portanto, uma validação de pré-implantação sobre conjuntos previamente rotulados, não pressupondo a disponibilidade imediata de rótulos em produção.

<a id="sec-3-2-3"></a>

#### 3.2.3 Preparação e Otimização do Modelo CatIss

A execução de inferências em CPU poderá representar uma parcela relevante do custo computacional, particularmente nos lotes maiores. Para verificar a viabilidade operacional, serão comparadas três alternativas de execução do mesmo CatIss: a implementação original em precisão de 32 bits, a exportação para ONNX Runtime em precisão de 32 bits e a versão ONNX com quantização dinâmica de 8 bits nas operações compatíveis. A quantização reduz a precisão numérica das representações empregadas na inferência e pode modificar tanto o custo computacional quanto as predições; a otimização de grafos e a quantização dinâmica de modelos da arquitetura Transformer são descritas na documentação do ONNX Runtime (ONNX Runtime Quantization, [s.d.]; ONNX Runtime Transformers, [s.d.]). Não serão realizados treinamento adicional ou ajuste dos pesos com os rótulos do piloto.

As alternativas serão submetidas ao mesmo lote estratificado de 600 registros, extraído exclusivamente da partição do piloto, com três repetições operacionais por alternativa, ordem balanceada por rotação, ambiente equivalente e parâmetros de tokenização, tamanho de lote de inferência e número de threads fixados. Serão registrados a duração da inferência, o pico de memória, o Macro-F1 e a revocação por classe. Entre as alternativas cuja perda absoluta no Macro-F1 e em cada revocação por classe não ultrapasse 0,01 em relação à implementação original, será selecionada aquela com menor mediana de duração da inferência; em caso de empate, será priorizado o menor pico de memória e, persistindo o empate, a implementação <a id="pdf-30"></a><sup>[PDF 30 · p. 29](../TCC_VITOR_PALADINI.pdf#page=30)</sup> original. Alternativas incompatíveis ou que não atendam aos critérios serão descartadas, mantendo-se a implementação original se nenhuma otimização for elegível. A tolerância de um ponto percentual constitui uma escolha operacional, e não uma garantia de equivalência estatística.

Os resultados do piloto serão apresentados separadamente dos experimentos principais. A versão selecionada será congelada antes do cálculo do baseline e da calibração, registrando-se o hash do artefato, formato, precisão numérica, versões das dependências e parâmetros de execução. Exatamente a mesma versão será utilizada na referência, na calibração, nas cinco configurações experimentais e na auditoria, sem novas otimizações durante os testes finais. A seleção não utilizará registros de referência, calibração, validação ou auditoria. Dessa forma, o ensaio-piloto constitui uma etapa preparatória de viabilidade, e não um fator experimental adicional: o overhead medido será interpretado como o custo dos mecanismos de validação condicionado à implementação selecionada, não como estimativa do custo para a versão original não otimizada.

<a id="sec-3-2-4"></a>

#### 3.2.4 Indução de Cenários Adversos

A seleção das condições experimentais fundamenta-se na necessidade de verificar tanto a conformidade estrutural dos dados quanto alterações em suas distribuições (Breck et al., 2019; Moreno-torres et al., 2012; Rabanser; Günnemann; Lipton, 2019). Serão investigadas quatro categorias, distribuídas em seis condições: controle, falhas de integridade, dois níveis de alteração temporal e dois níveis de alteração das proporções das classes. A condição de controle permitirá observar bloqueios indevidos em dados sem alterações intencionais; os cenários adversos permitirão investigar o comportamento das configurações diante de inconsistências e mudanças de composição, sem presumir que toda alteração de distribuição implique perda preditiva.

- S0 – Controle: lotes íntegros, amostrados aleatoriamente da respectiva partição, sem alterações induzidas, de modo a representar sua composição de classes e períodos em expectativa.

- S1 – Falhas de integridade: inconsistências em 20% dos registros, igualmente distribuídas entre texto vazio, ausência do campo textual obrigatório e rótulo inválido, sem sobreposição entre os registros alterados. A ausência do campo será representada no formato de registros individuais, de forma a não eliminar a coluna de todos os demais registros. A intensidade de 20% constitui uma condição de estresse, preservando a maioria dos registros válidos.

- S2 – Alteração temporal moderada: lotes com 50% de registros anteriores a 2021 e 50% de registros de 2021, atribuindo a cada grupo temporal aproximadamente as mesmas proporções de classes do conjunto de referência.

<a id="pdf-31"></a><sup>[PDF 31 · p. 30](../TCC_VITOR_PALADINI.pdf#page=31)</sup>

- S3 – Alteração temporal intensa: lotes constituídos integralmente por registros anteriores a 2021, preservando aproximadamente as proporções de classes de referência.

- S4 – Alteração moderada da distribuição de classes: lotes compostos por 75% de registros da classe bug e 12,5% de cada uma das outras classes.

- S5 – Alteração intensa da distribuição de classes: lotes compostos por 90% de registros da classe bug e 5% de cada uma das outras classes.

A base consolidada apresenta aproximadamente 74,6% dos registros no ano de 2021. Assim, as condições S2 e S3 modificam a composição temporal utilizando textos reais, em vez de inserir frases artificiais, inspirando-se na investigação de mudanças de distribuição entre períodos (Koh et al., 2021). A preservação aproximada das proporções das classes reduz a interferência de alterações marginais dos rótulos; a diferença de período, entretanto, não será considerada evidência suficiente de data drift, cuja presença será investigada por meio dos indicadores textuais. As condições S4 e S5 serão construídas por amostragem aleatória dentro de cada classe, sem alteração dos textos ou dos rótulos, buscando aproximar a hipótese de label shift descrita por Lipton, Wang e Smola (2018). Os níveis adotados representam intensidades de manipulação da composição dos dados, não magnitudes garantidas de desvio ou estimativas de sua frequência em produção. O efeito observado poderá depender também da composição lexical e dos repositórios presentes nos lotes.

Para cada uma das seis condições, serão construídas cinco réplicas, cada uma formada por um lote de validação de 600 registros e um lote de auditoria de 1.200 registros, totalizando 30 pares de lotes. Os tamanhos foram escolhidos como compromisso entre custo de inferência, representação de classes minoritárias e precisão da auditoria: na condição S5, por exemplo, cada classe minoritária terá 30 ocorrências no lote de validação e 60 no lote de auditoria. A utilização de cinco réplicas reduz a dependência de uma única composição, mas não garante elevada potência estatística nem independência populacional. A seleção será realizada sem reposição dentro de cada lote e sem sobreposição entre as réplicas de uma mesma condição. A reutilização entre condições distintas de uma mesma partição será permitida, documentada e considerada na interpretação, sem tratar essas observações como independentes. Serão utilizadas sementes derivadas da semente 100 para validação e 200 para auditoria, por condição e réplica, com os valores registrados nos manifestos. Os arredondamentos das contagens de classes serão realizados pelo método dos maiores restos, preservando o tamanho total dos lotes. A viabilidade das combinações será verificada antes dos testes, sem ajuste a partir das decisões ou dos resultados da auditoria.

O Quadro 2 sintetiza as condições propostas. Cada lote de validação será avaliado pelas cinco configurações, resultando em 150 decisões experimentais no nível principal de rigor. A auditoria avaliará cada réplica independentemente das configurações, evitando multiplicar suas observações pelas decisões dos mecanismos.

<a id="pdf-32"></a><sup>[PDF 32 · p. 31](../TCC_VITOR_PALADINI.pdf#page=32)</sup>

<a id="quadro-2"></a>

**Quadro 2 – Matriz dos cenários experimentais**

| Código | Cenário | Composição do lote |
| --- | --- | --- |
| S0 | Controle | Dados íntegros, sem alterações intencionais. |
| S1 | Falhas de integridade | 20% dos registros com inconsistências estruturais. |
| S2 | Alteração temporal moderada | 50% dos registros anteriores a 2021. |
| S3 | Alteração temporal intensa | 100% dos registros anteriores a 2021. |
| S4 | Label shift moderado | 75% de registros da classe bug. |
| S5 | Label shift intenso | 90% de registros da classe bug. |

Fonte: Autoria própria (2026).

<a id="sec-3-2-5"></a>

#### 3.2.5 Desenvolvimento e Execução dos Pipelines

O pipeline experimental será implementado no GitHub Actions e compartilhará, entre as configurações, as etapas de obtenção do código, preparação do ambiente, instalação de dependências, carregamento do modelo, testes funcionais e preparação do artefato de implantação. Os testes funcionais verificarão o carregamento da aplicação, uma chamada de inferência sobre uma entrada válida fixa e a conformidade do formato de saída, independentemente do lote candidato. A adoção de uma estrutura comum permite comparar os mecanismos adicionais mantendo constantes os componentes compartilhados. Serão estabelecidas as seguintes configurações:

- A) Tradicional: exclusivamente as etapas comuns e os testes funcionais, sem validação específica do lote candidato. Representa a referência experimental sem os mecanismos investigados, não uma caracterização de todas as esteiras convencionais.

- B) Validação por acurácia: acrescenta um critério de aceitação baseado na acurácia global do classificador, constituindo uma referência preditiva simplificada.

- C) Validação de dados: acrescenta verificações de integridade e indicadores de distribuição, sem critérios de desempenho preditivo.

- D) Validação de desempenho preditivo: acrescenta critérios baseados no Macro-F1 e na revocação por classe, sem verificações específicas de integridade ou distribuição.

- E) Validação combinada: integra os mecanismos de C e D, verificando inicialmente a integridade, seguida da distribuição dos dados e do desempenho preditivo, quando as verificações obrigatórias anteriores forem satisfeitas.

As configurações A, C, D e E compõem a análise de ablação dos mecanismos de validação de dados e desempenho, enquanto B constitui uma referência adicional para avaliar a escolha das métricas preditivas. O Quadro 3 sintetiza os mecanismos habilitados. A comparação permitirá investigar sua contribuição individual e combinada, sem interpretar a detecção de <a id="pdf-33"></a><sup>[PDF 33 · p. 32](../TCC_VITOR_PALADINI.pdf#page=33)</sup> violações explicitamente previstas nas regras de integridade como evidência de generalização para falhas desconhecidas.

<a id="quadro-3"></a>

**Quadro 3 – Mecanismos de validação por configuração experimental**

| Mecanismo de validação | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- |
| Testes funcionais | Sim | Sim | Sim | Sim | Sim |
| Acurácia | Não | Sim | Não | Não | Não |
| Integridade dos dados | Não | Não | Sim | Não | Sim |
| Distribuição dos dados | Não | Não | Sim | Não | Sim |
| Macro-F1 | Não | Não | Não | Sim | Sim |
| Revocação por classe | Não | Não | Não | Sim | Sim |

Fonte: Autoria própria (2026).

As decisões serão classificadas em quatro estados: aprovação (pass), quando todos os critérios obrigatórios forem satisfeitos; aprovação com alerta (warning), quando houver desvio de distribuição sem violação de critérios obrigatórios; bloqueio (fail), quando um critério obrigatório avaliado não for atendido; e falha de execução (error), quando uma avaliação obrigatória não puder ser concluída devido a uma falha técnica. A implantação experimental será autorizada somente nos estados de aprovação e aprovação com alerta. A configuração A poderá reprovar testes funcionais, embora não avalie o lote; alertas de distribuição serão exclusivos de C e E. Em B e D, dados inválidos que impossibilitem a inferência ou o cálculo válido das métricas resultarão em falha de execução, sem atribuir ao mecanismo uma capacidade de validação estrutural que não possui. Não serão realizadas correções silenciosas ou exclusões de registros. Os motivos, os indicadores calculados e a etapa de encerramento serão registrados; etapas não alcançadas serão identificadas como não executadas.

Os mecanismos de validação serão organizados em quatro regras:

- Integridade ($I$): exigência de identificador único, campo textual presente e não vazio após remoção de espaços, e rótulo pertencente às três categorias. Qualquer violação provocará bloqueio em C e E, sem executar as verificações subsequentes.

- Distribuição ($D$): cálculo da divergência de Jensen-Shannon sobre frequências lexicais e da distância de variação total sobre as proporções das classes, conforme as Equações 3 e 5. Em C e E, valores superiores aos respectivos limiares produzirão alerta, sem bloqueio isolado.

- Acurácia ($P_A$): na configuração B, o resultado inferior ao limite calibrado provocará bloqueio.

- Desempenho preditivo ($P$): nas configurações D e E, a aprovação exigirá que o Macro-F1 e a revocação das três classes sejam iguais ou superiores aos respectivos limites calibrados. A ausência de classe verdadeira que impossibilite o cálculo de <a id="pdf-34"></a><sup>[PDF 34 · p. 33](../TCC_VITOR_PALADINI.pdf#page=34)</sup> uma revocação obrigatória impedirá a avaliação e será registrada como falha de execução; na presença da classe, uma revocação sem acertos será igual a zero. Para o F1, quando não houver predições da classe presente, será adotado valor zero.

Para o indicador lexical, serão extraídos somente o título e o corpo das issues, excluindo os metadados de data, autor e repositório por meio dos delimitadores da representação original. Os textos serão convertidos em minúsculas e tokenizados por sequências alfanuméricas, preservando-se termos técnicos e números. O vocabulário será formado pelos 2.000 termos mais frequentes do conjunto de referência, com desempate lexicográfico, e uma categoria adicional reunirá os demais termos. As frequências serão agregadas por lote e normalizadas pela quantidade total de tokens, excluindo o marcador de corpo ausente apenas quando corresponder ao valor literal de ausência. Essa transformação será exclusiva do detector lexical, sem modificar a entrada do CatIss. Casos em que não seja possível extrair o conteúdo ou construir a distribuição serão registrados como falhas de avaliação. O vocabulário e as distribuições de referência permanecerão congelados. A representação lexical foi escolhida por sua simplicidade e menor custo em relação a um detector baseado em novos embeddings, sem pretender capturar todos os tipos de desvio semântico.

Os limiares serão calibrados exclusivamente nos conjuntos de referência e calibração, após a seleção e o congelamento do artefato no ensaio-piloto. Inicialmente serão obtidas as predições e as distribuições lexical e de classes do conjunto de referência, constituindo o baseline. No conjunto de calibração, serão geradas 10.000 amostras aleatórias por tamanho de lote considerado (60, 600 e 6.000), sem reposição dentro de cada amostra e permitindo reutilização entre amostras. Serão armazenadas as predições e contagens lexicais individuais para evitar novas inferências durante a amostragem. As amostras não terão proporções de classes rigidamente fixadas, de modo a preservar sua variabilidade; amostras com ausência de classe terão suas métricas correspondentes registradas como não avaliáveis, e a frequência dessas ocorrências será reportada. A calibração da regra P utilizará as amostras com as três classes presentes. A calibração por tamanho busca evitar que diferenças de variabilidade amostral sejam confundidas com diferenças de rigor.

Para o nível nominal principal $\alpha=0{,}05$, o limite da acurácia será o quantil inferior $\alpha$ da distribuição de calibração; os limites do Macro-F1 e da revocação por classe serão os quantis inferiores $\alpha/4$ de suas distribuições; e os limiares dos dois indicadores de distribuição serão os quantis superiores $1-\alpha/2$. A divisão do nível nominal entre múltiplos indicadores segue o princípio de Bonferroni, buscando limitar a frequência conjunta de ultrapassagens sob condições semelhantes às de calibração, sem garantir a mesma taxa em novos lotes. Os quantis serão calculados por interpolação linear e registrados com precisão integral, juntamente com as sementes e os parâmetros de execução. Os conjuntos finais de validação e auditoria não participarão da definição ou do ajuste desses valores. O nível principal será utilizado nos dois experimentos, e os demais níveis serão avaliados na análise de sensibilidade descrita na Seção 3.2.7.

<a id="pdf-35"></a><sup>[PDF 35 · p. 34](../TCC_VITOR_PALADINI.pdf#page=35)</sup>

<a id="sec-3-2-6"></a>

#### 3.2.6 Avaliação da Eficácia e Auditoria Independente

A avaliação compreenderá três dimensões: desempenho preditivo, adequação das decisões de implantação e eficiência operacional. Para caracterizar o classificador, serão calculadas acurácia, precisão, revocação e F1 por classe, além do Macro-F1 e da matriz de confusão. Durante as execuções cronometradas, serão calculadas apenas as métricas exigidas pelos mecanismos habilitados. Na avaliação de eficácia e na auditoria, as métricas adicionais poderão ser calculadas a partir das predições armazenadas, inclusive para condições cuja implantação tenha sido bloqueada, desde que os dados permitam uma avaliação válida. O processamento da auditoria e da análise de sensibilidade não integrará o tempo medido dos pipelines.

O experimento de eficácia utilizará as seis condições e as cinco réplicas descritas na matriz experimental, totalizando 30 lotes candidatos e 150 decisões no nível principal de rigor. Cada configuração será avaliada uma vez por lote, pois a repetição da mesma decisão determinística não constitui nova evidência experimental. Para reduzir a quantidade de inferências, as predições dos lotes válidos poderão ser compartilhadas entre as configurações B, D e E, utilizando os mesmos módulos de cálculo e decisão empregados no fluxo automatizado. Serão preservadas as regras de habilitação, precedência, interrupção e tratamento de erros de cada configuração, sem utilizar resultados da auditoria para produzir decisões. Os casos de dados inválidos serão avaliados pelo fluxo de processamento correspondente, sem substituir entradas ou imputar predições. A equivalência entre a avaliação com reaproveitamento de predições e a execução efetiva do pipeline será verificada em testes de integração antes dos experimentos finais. Esse reaproveitamento será restrito à avaliação de eficácia; não será utilizado para estimar o custo operacional de uma configuração.

A auditoria independente determinará a adequação de cada réplica mediante critérios estabelecidos antes da execução dos experimentos. Para a integridade, será utilizado um manifesto de transformações contendo os identificadores e as violações introduzidas nos lotes candidatos e de auditoria, conferidos por uma rotina independente das verificações do gate. A presença de uma violação obrigatória no lote candidato determinará sua inadequação estrutural, sem depender da coincidência de resultados entre dois lotes distintos. O cenário S1, por conter registros inválidos, não será utilizado para concluir sobre perda preditiva do modelo em dados íntegros. Nos demais cenários, a adequação preditiva será estimada no lote de auditoria correspondente, composto por registros distintos e submetido à mesma condição experimental do lote candidato. A referência de adequação preditiva é, portanto, uma estimativa da condição representada pelos lotes, e não uma observação direta do desempenho de toda a população.

A avaliação preditiva será inspirada no princípio de não inferioridade, comparando o desempenho de auditoria ao desempenho observado no conjunto de referência. A definição prévia de uma diferença de relevância prática é discutida por Lakens (2017). Será proposta uma margem experimental de cinco pontos percentuais absolutos ($\delta=0{,}05$) para o Macro-F1 e para cada revocação por classe, independentemente dos limiares calibrados para os gates. A margem deverá ser validada antes dos testes finais, considerando os requisitos de qualidade <a id="pdf-36"></a><sup>[PDF 36 · p. 35](../TCC_VITOR_PALADINI.pdf#page=36)</sup> do classificador; na ausência de um requisito externo de negócio, será interpretada como um critério experimental explícito, e as conclusões serão restritas a esse critério. Em particular, o procedimento avaliará perdas em relação ao modelo de referência, não certificará que esse modelo atende a um nível absoluto de qualidade em produção.

Para cada métrica $m$, será calculada a diferença $\Delta_m=m_{aud}-m_{ref}$. A incerteza será estimada por 10.000 reamostragens com reposição (bootstrap), realizadas separadamente nos conjuntos de referência e auditoria e estratificadas pelos rótulos verdadeiros, preservando as proporções das classes de cada conjunto (Efron; Tibshirani, 1993). Serão reutilizados os pares de rótulos e predições previamente obtidos. Para as quatro métricas obrigatórias, serão calculados intervalos percentílicos individuais de 98,75%, correspondentes a um ajuste de Bonferroni para cobertura conjunta nominal de 95% por réplica, sob as premissas da estimação. Essa cobertura não se estende automaticamente a todas as réplicas, e a reamostragem de registros pressupõe representatividade da amostra e independência aproximada; a possível dependência entre issues do mesmo repositório será discutida como limitação. Sejam $L_m$ e $U_m$ os limites inferior e superior do intervalo de confiança de $\Delta_m$. A classificação da auditoria obedecerá à seguinte regra:

- Adequada: ausência de violações de integridade e $L_m\ge -\delta$ para todas as métricas obrigatórias.

- Inadequada: presença de violação obrigatória de integridade ou $U_m < -\delta$ para pelo menos uma métrica obrigatória.

- Inconclusiva: ausência de violações obrigatórias, sem evidências suficientes para enquadramento nas condições anteriores ou sem possibilidade de estimar uma métrica necessária.

A auditoria será executada uma única vez por réplica, permanecendo sua classificação fixa para todas as configurações e níveis de rigor. A ocorrência de desvio lexical ou mudança nas proporções das classes não determinará, isoladamente, a inadequação. Quando uma métrica preditiva apresentar denominador nulo, sua definição e possibilidade de cálculo serão tratadas de acordo com a presença da classe verdadeira; resultados não avaliáveis serão identificados explicitamente. Os requisitos, as sementes e o método de cálculo dos intervalos serão registrados antes dos testes finais, sem redefinição retrospectiva com base nas decisões dos gates.

<a id="sec-3-2-7"></a>

#### 3.2.7 Adequação das Decisões e Análise de Sensibilidade

A matriz de confusão operacional terá como unidade de observação a decisão de uma configuração sobre um lote, confrontada com a adequação determinada pela auditoria independente. O bloqueio será considerado a decisão positiva: o Verdadeiro Positivo (VP) corresponde ao bloqueio de condição inadequada; o Verdadeiro Negativo (VN), à aprovação de condição adequada; o Falso Positivo (FP), ao bloqueio de condição adequada; e o Falso Negativo (FN), à <a id="pdf-37"></a><sup>[PDF 37 · p. 36](../TCC_VITOR_PALADINI.pdf#page=37)</sup> aprovação de condição inadequada. A aprovação com alerta será contabilizada como aprovação, registrando-se separadamente os alertas emitidos. A eficácia das decisões de cada configuração experimental será avaliada por meio da sensibilidade, da especificidade, da precisão dos bloqueios e da taxa de aprovações indevidas, calculadas conforme as Equações 11 a 14, apresentadas no referencial teórico.

As métricas serão calculadas por configuração, acompanhadas das contagens absolutas e dos respectivos denominadores. Casos inconclusivos e falhas técnicas serão relatados separadamente, sem integrar a matriz de confusão operacional. Denominadores nulos resultarão em métricas não avaliáveis. Complementarmente, será apresentada a proporção de condições inadequadas cuja implantação não foi autorizada, considerando tanto bloqueios quanto falhas de execução. Os alertas serão caracterizados por condição, indicador e frequência.

A análise de sensibilidade investigará a influência do rigor dos critérios sobre as decisões, considerando o compromisso entre a detecção de condições inadequadas e os bloqueios indevidos (Fawcett, 2006). Serão utilizados os níveis nominais $\alpha\in\{0{,}025;\ 0{,}05;\ 0{,}10\}$, correspondentes às condições permissiva, intermediária e rigorosa. Para a acurácia será utilizado o quantil inferior $\alpha$; para o Macro-F1 e as revocações, o quantil inferior $\alpha/4$; e para os indicadores de distribuição, o quantil superior $1-\alpha/2$. A regra de integridade permanecerá inalterada. Os limiares serão calculados exclusivamente com os dados de calibração e aplicados aos indicadores previamente armazenados, mantendo fixos os lotes, as predições e a classificação da auditoria. As decisões que não dependem dos limiares serão mantidas, e não serão reconstruídos indicadores de etapas que não seriam alcançadas em determinada configuração. A análise produzirá até 450 classificações de decisões nos três níveis de rigor, sem representar novas réplicas independentes ou exigir novas inferências apenas para alterar os limiares. O nível intermediário constituirá a configuração principal, sem seleção retrospectiva do nível mais favorável.

<a id="sec-3-2-8"></a>

#### 3.2.8 Avaliação da Eficiência Operacional e Consolidação dos Resultados

O experimento de eficiência será conduzido separadamente da avaliação de eficácia, com o objetivo de caracterizar a magnitude e a escalabilidade do custo introduzido pelos mecanismos de validação. Serão utilizados lotes íntegros de 60, 600 e 6.000 registros da partição de validação experimental, com presença das três classes e composição próxima à referência. Esses tamanhos representam três ordens de grandeza, permitindo investigar a influência da quantidade de registros processados sem repetir todas as condições adversas. Para cada tamanho, será fixado um lote e realizadas cinco repetições operacionais das cinco configurações, totalizando 75 execuções efetivas no GitHub Actions. A seleção dos tamanhos e das cinco repetições constitui uma escolha de viabilidade, que deverá ser confirmada na execução preliminar; as estimativas representarão os lotes e o ambiente avaliados, sem generalização automática a todos os volumes ou condições de produção.

As configurações utilizarão a mesma versão do artefato, a mesma imagem de executor, configurações equivalentes de CPU, políticas de cache e instalação de dependências, sem reutilização <a id="pdf-38"></a><sup>[PDF 38 · p. 37](../TCC_VITOR_PALADINI.pdf#page=38)</sup> de predições entre execuções cronometradas. Para cada tamanho e repetição, as cinco configurações constituirão um bloco de comparação sobre o mesmo lote, sendo executadas em sequência sem concorrência intencional. A ordem será alternada por rotação de uma permutação inicial gerada com semente 300, de modo que cada configuração ocupe cada posição uma vez nas cinco repetições. A fila do GitHub Actions (queue time) será excluída da duração efetiva, enquanto a preparação do ambiente, os testes funcionais, a integridade, os indicadores de distribuição, a inferência, o cálculo das métricas e a disponibilização do artefato serão registrados separadamente quando executados. O tempo de CPU e o pico de memória dos processos de validação serão coletados mediante instrumentação uniforme, registrando-se os limites das ferramentas de medição. Serão diferenciadas execuções completas, bloqueios antecipados e falhas técnicas, evitando comparar etapas não executadas como se tivessem sido concluídas. O custo observado em condições adversas será apresentado apenas quando houver medições correspondentes, sem extrapolar automaticamente os resultados do experimento com dados íntegros.

Para cada configuração $c\in\{B,C,D,E\}$, tamanho de lote $n$ e repetição $r$, o overhead temporal em relação à configuração tradicional A será calculado pela Equação 15. Serão apresentados a mediana, a média, a amplitude e o intervalo interquartil das diferenças observadas, além das durações individuais por etapa, do tempo de CPU e do pico de memória. A duração total incluirá os procedimentos efetivamente realizados por cada configuração, e o trecho posterior à preparação do ambiente será apresentado separadamente para distinguir o custo das validações do custo de inicialização.

<a id="eq-15"></a>

$$
d_{c,n,r}=T_{c,n,r}-T_{A,n,r}\tag{15}
$$

Em caráter exploratório, serão estimados intervalos de confiança percentílicos de 95% para a diferença média de duração, mediante 10.000 reamostragens dos cinco blocos de execução por tamanho, preservando o pareamento entre a configuração avaliada e a referência (Efron; Tibshirani, 1993). Considerando o pequeno número de repetições, os intervalos serão interpretados com cautela e acompanhados dos valores individuais; caso se observe dependência temporal relevante ou falhas que impeçam a comparação de blocos equivalentes, serão apresentadas apenas estatísticas descritivas das observações comparáveis. Não serão utilizados testes de significância como critério principal, pois o interesse consiste em quantificar a magnitude do custo adicional e sua variação com o tamanho do lote. As repetições operacionais não serão contabilizadas como novas réplicas de dados nem utilizadas para estimar a eficácia dos gates.

Ao final, serão consolidados os registros relativos à condição experimental, réplica, configuração, nível de rigor, identificadores e sementes dos lotes, versões do código, dos dados e do modelo, métricas, estado da decisão, motivo de encerramento e recursos consumidos. Os resultados dos dois experimentos serão discutidos conjuntamente, considerando os benefícios dos mecanismos de validação e seus custos operacionais, bem como a incerteza da auditoria, <a id="pdf-39"></a><sup>[PDF 39 · p. 38](../TCC_VITOR_PALADINI.pdf#page=39)</sup> as limitações da representação lexical, a composição dos lotes, a origem dos dados e a variabilidade da infraestrutura de execução. O custo operacional será interpretado em função do artefato selecionado no piloto, sem extrapolação para outras implementações de inferência. A análise permanecerá restrita à validação pré-implantação do classificador fixo, não abrangendo retreinamento, monitoramento contínuo em produção ou avaliação da eficácia de um ciclo completo de MLOps.

<a id="pdf-40"></a><sup>[PDF 40 · p. 39](../TCC_VITOR_PALADINI.pdf#page=40)</sup>

<a id="referencias"></a>

## REFERÊNCIAS

ALLA, S.; ADARI, S. K. Beginning MLOps with MLFlow: Deploy Models in AWS SageMaker, Google Cloud, and Microsoft Azure. 1. ed. Berkeley, CA: Apress, 2021. ISBN 978-1-4842-6549-9. Disponível em: <https://doi.org/10.1007/978-1-4842-6549-9>. Acesso em: 26 nov. 2026.

BADE, S. From experimentation to enterprise reality: Why mlops is the backbone of production ai. Journal of International Crisis and Risk Communication Research, v. 9, n. 1, p. 17–26, 2026. Disponível em: <https://jicrcr.com/index.php/jicrcr/article/view/3563>. Acesso em: 13 ago. 2026.

BHARADWAJ, S.; KADAM, T. Github issue classification using bert-style models. In: PROCEEDINGS OF THE 1ST INTERNATIONAL WORKSHOP ON NATURAL LANGUAGE-BASED SOFTWARE ENGINEERING. 2023, New York, NY, USA. Anais [...] New York, NY, USA: Association for Computing Machinery, 2023. p. 40–43. ISBN 9781450393430. Disponível em: <https://doi.org/10.1145/3528588.3528663>. Acesso em: 21 ago. 2026.

BRECK, E. et al. Data validation for machine learning. In: USENIX WORKSHOP ON TACKLING COMPUTER SYSTEMS PROBLEMS WITH MACHINE LEARNING TECHNIQUES. 2019. Anais [...] [s.n.], 2019. Disponível em: <https://api.semanticscholar.org/CorpusID:182180482>. Acesso em: 24 set. 2026.

CAWLEY, G. C.; TALBOT, N. L. C. On over-fitting in model selection and subsequent selection bias in performance evaluation. Journal of Machine Learning Research, v. 11„ p. 2079–2107, 2010. Disponível em: <https://jmlr.org/papers/v11/cawley10a.html>. Acesso em: 26 nov. 2026.

EFRON, B.; TIBSHIRANI, R. J. An Introduction to the Bootstrap. New York: Chapman and Hall, 1993. Disponível em: <https://doi.org/10.1201/9780429246593>. Acesso em: 26 nov. 2026.

EKEN, B. et al. A multivocal review of mlops practices, challenges and open issues. ACM Computing Surveys, v. 58, n. 2, p. 1 – 35, 2025. Disponível em: <https://dl.acm.org/doi/10.1145/3747346>. Acesso em: 17 set. 2026.

FAUBEL, L.; SCHMID, K.; EICHELBERGER, H. Mlops challenges in industry 4.0. SN Computer Science, v. 4, n. 5, p. 828, 2023. Disponível em: <https://doi.org/10.1007/s42979-023-02282-2>. Acesso em: 12 ago. 2026.

FAWCETT, T. An introduction to roc analysis. Pattern Recognition Letters, v. 27, n. 8, p. 861–874, 2006. Disponível em: <https://doi.org/10.1016/j.patrec.2005.10.010>. Acesso em: 26 nov. 2026.

GARG, S. et al. On continuous integration / continuous delivery for automated deployment of machine learning models using mlops. In: 2021 IEEE FOURTH INTERNATIONAL CONFERENCE ON ARTIFICIAL INTELLIGENCE AND KNOWLEDGE ENGINEERING (AIKE). 2021. Anais [...] [s.n.], 2021. p. 25–28. Disponível em: <https://ieeexplore.ieee.org/document/9723793>. Acesso em: 22 ago. 2026.

GHALEB, T. A.; ABDULJALIL, O.; HASSAN, S. Ci/cd configuration practices in open source android apps: An empirical study. ACM Trans. Softw. Eng. Methodol., Association for Computing Machinery New York, NY, USA v. 35, n. 2, p. 1–40, jan. 2026. ISSN 1049-331X. Disponível em: <https://doi.org/10.1145/3736758>. Acesso em: 17 set. 2026.

<a id="pdf-41"></a><sup>[PDF 41 · p. 40](../TCC_VITOR_PALADINI.pdf#page=41)</sup>

GitHub . About GitHub-hosted runners. [S.l.], 2023. Disponível em: <https://docs.github.com/pt/actions/using-github-hosted-runners/about-github-hosted-runners>. Acesso em: 05 out. 2026.

Great Expectations. GX Core Overview, . [s.d.]. Disponível em: <https://docs.greatexpectations.io/docs/core/introduction/gx_overview/>. Acesso em: 26 nov. 2026.

HELMER, L. et al. Towards trustworthy ai engineering - a case study on integrating an ai audit catalog into mlops processes. In: PROCEEDINGS OF THE 2ND INTERNATIONAL WORKSHOP ON RESPONSIBLE AI ENGINEERING. 2024, New York, NY, USA. Anais [...] New York, NY, USA: Association for Computing Machinery, 2024. p. 1–7. ISBN 9798400705724. RAIE ’24. Disponível em: <https://doi.org/10.1145/3643691.3648584>. Acesso em: 20 ago. 2026.

HERIYANI, N.; MERLINA, N. Integrating mlops for monitoring, drift detection, and adaptive retraining in sensor systems. Computer Science (CO-SCIENCE), v. 6, n. 2, p. 154–163, jul 2026. Disponível em: <https://jurnal.bsi.ac.id/index.php/co-science/article/view/12409>. Acesso em: 31 ago. 2026.

ISHIKAWA, F.; YOSHIOKA, N. How do engineers perceive difficulties in engineering of machine-learning systems? - questionnaire survey. In: 2019 IEEE/ACM JOINT 7TH INTERNATIONAL WORKSHOP ON CONDUCTING EMPIRICAL STUDIES IN INDUSTRY (CESI) AND 6TH INTERNATIONAL WORKSHOP ON SOFTWARE ENGINEERING RESEARCH AND INDUSTRIAL PRACTICE (SERIP). 2019. Anais [...] [s.n.], 2019. p. 2–9. Disponível em: <https://ieeexplore.ieee.org/document/8836142>. Acesso em: 31 ago. 2026.

IZADI, M. Catiss: an intelligent tool for categorizing issues reports using transformers. In: PROCEEDINGS OF THE 1ST INTERNATIONAL WORKSHOP ON NATURAL LANGUAGE-BASED SOFTWARE ENGINEERING. 2022. Anais [...] ACM, 2022. p. 44–47. Disponível em: <http://dx.doi.org/10.1145/3528588.3528662>. Acesso em: 22 ago. 2026.

KARAMITSOS, I.; ALBARHAMI, S.; APOSTOLOPOULOS, C. Applying devops practices of continuous automation for machine learning. Inf., v. 11, n. 7, p. 363, 2020. Disponível em: <https://www.mdpi.com/2078-2489/11/7/363>. Acesso em: 16 ago. 2026.

KARLAS, B. et al. Building continuous integration services for machine learning. In: PROCEEDINGS OF THE 26TH ACM SIGKDD INTERNATIONAL CONFERENCE ON KNOWLEDGE DISCOVERY AND DATA MINING. 2020. Anais [...] Association for Computing Machinery, 2020. p. 2933–2941. Disponível em: <https://doi.org/10.1145/3394486.3403290>. Acesso em: 22 set. 2026.

KATARIA, V.; KUMAR, N.; MERUGA, V. B. Anomaly detection and exceedance forecasting in iot sensor networks: An mlops pipeline approach. In: 2026 6TH MIDDLE EAST AND NORTH AFRICA COMMUNICATIONS CONFERENCE (MENACOMM). 2026. Anais [...] [s.n.], 2026. p. 1–8. Disponível em: <https://ieeexplore.ieee.org/document/11532803>. Acesso em: 23 ago. 2026.

KODI, D. Efficient ci/cd strategies: Integrating git with automated testing and deployment. World Journal of Advanced Research and Reviews, v. 20, n. 2, p. 1517–1530, 11 2023. Disponível em: <https://www.researchgate.net/publication/390741281_Efficient_CICD_Strategies_Integrating_Git_with_automated_testing_and_deployment>. Acesso em: 17 set. 2026.

KOH, P. W. et al. WILDS: A benchmark of in-the-wild distribution shifts. In: PROCEEDINGS OF THE 38TH INTERNATIONAL CONFERENCE ON MACHINE LEARNING. 139 de Proceedings of Machine Learning Research., 2021. Anais [...] PMLR, 2021. p. 5637–5664. Disponível em: <https://proceedings.mlr.press/v139/koh21a.html>. Acesso em: 26 nov. 2026.

<a id="pdf-42"></a><sup>[PDF 42 · p. 41](../TCC_VITOR_PALADINI.pdf#page=42)</sup>

KREUZBERGER, D.; KüHL, N.; HIRSCHL, S. Machine learning operations (mlops): Overview, definition, and architecture. IEEE Access, v. 11, n. sem fascículo, p. 31866–31879, 2023. Disponível em: <https://ieeexplore.ieee.org/document/10081336>. Acesso em: 20 ago. 2026.

KREUZBERGER, D.; KüHL, N.; HIRSCHL, S. Machine learning operations (mlops): Overview, definition, and architecture. IEEE Access, v. 11„ p. 31866–31879, 2023. Disponível em: <https://ieeexplore.ieee.org/document/10081336>. Acesso em: 9 dez. 2026.

LAKENS, D. Equivalence tests: A practical primer for t tests, correlations, and meta-analyses. Social Psychological and Personality Science, v. 8, n. 4, p. 355–362, 2017. Disponível em: <https://doi.org/10.1177/1948550617697177>. Acesso em: 26 nov. 2026.

LIN, J. Divergence measures based on the shannon entropy. IEEE Transactions on Information Theory, IEEE v. 37, n. 1, p. 145–151, 1 1991. Disponível em: <https://doi.org/10.1109/18.61115>. Acesso em: 26 nov. 2026.

LIPTON, Z. C.; WANG, Y.-X.; SMOLA, A. J. Detecting and correcting for label shift with black box predictors. In: PROCEEDINGS OF THE 35TH INTERNATIONAL CONFERENCE ON MACHINE LEARNING. 80 de Proceedings of Machine Learning Research., 2018. Anais [...] PMLR, 2018. p. 3122–3130. Disponível em: <https://proceedings.mlr.press/v80/lipton18a.html>. Acesso em: 26 nov. 2026.

MAHIDA, A. A review on continuous integration and continuous deployment (ci/cd) for machine learning. International Journal of Science and Research, v. 10, n. 3, p. 1967–1970, 2021. Disponível em: <https://www.ijsr.net/getabstract.php?paperid=SR24314131827>. Acesso em: 18 set. 2026.

MORENO-TORRES, J. G. et al. A unifying view on dataset shift in classification. Pattern Recognition, v. 45, n. 1, p. 521–530, 2012. ISSN 0031-3203. Disponível em: <https://www.sciencedirect.com/science/article/pii/S0031320311002901>. Acesso em: 05 out. 2026.

NELLUTLA, N. Mlops 2.0: A reference architecture for ci/cd with always-on data quality gates. International Journal of Artificial Intelligence and Machine Learning, v. 6, n. 01, p. 118–131, Jan. 2026. Disponível em: <https://www.svedbergopen.com/index.php/ijaiml/article/view/8>. Acesso em: 11 ago. 2026.

ONNX Runtime Quantization. Quantize ONNX Models, . [s.d.]. Disponível em: <https://onnxruntime.ai/docs/performance/model-optimizations/quantization.html>. Acesso em: 26 nov. 2026.

ONNX Runtime Transformers. Transformer Model Optimization Tool, . [s.d.]. Disponível em: <https://onnxruntime.ai/docs/performance/transformers-optimization.html>. Acesso em: 26 nov. 2026.

OPENJA, M. et al. An empirical study of testing machine learning in the wild. ACM Transactions on Software Engineering and Methodology, v. 34, n. 1, p. 1–63, 2024. Disponível em: <https://doi.org/10.1145/3680463>. Acesso em: 22 set. 2026.

RABANSER, S.; GÜNNEMANN, S.; LIPTON, Z. C. Failing loudly: An empirical study of methods for detecting dataset shift. In: ADVANCES IN NEURAL INFORMATION PROCESSING SYSTEMS. 32., 2019. Anais [...] Curran Associates, Inc., 2019. Disponível em: <https://dl.acm.org/doi/10.5555/3454287.3454412>. Acesso em: 26 nov. 2026.

SHAHIN, M.; BABAR, M. A.; ZHU, L. Continuous integration, delivery and deployment: A systematic review on approaches, tools, challenges and practices. IEEE Access, v. 5„ p. <a id="pdf-43"></a><sup>[PDF 43 · p. 42](../TCC_VITOR_PALADINI.pdf#page=43)</sup> 3909–3943, 2017. Disponível em: <https://doi.org/10.1109/ACCESS.2017.2685629>. Acesso em: 26 nov. 2026.

SINGAVARAPU, V. Automated data quality gates for ai training pipelines. American Journal of Technology, v. 4, n. 3, p. 37–62, Dec. 2025. Disponível em: <https://gprjournals.org/journals/index.php/ajt/article/view/455>. Acesso em: 24 ago. 2026.

SonarSource. Understanding Quality Gates: SonarQube Community Build, . [s.d.]. Disponível em: <https://docs.sonarsource.com/sonarqube-community-build/quality-standards-administration/managing-quality-gates/introduction-to-quality-gates>. Acesso em: 26 nov. 2026.

TensorFlow. TensorFlow Data Validation: Checking and Analyzing Your Data, . 2021. Disponível em: <https://www.tensorflow.org/tfx/guide/tfdv>. Acesso em: 26 nov. 2026.

THARWAT, A. Classification assessment methods. Applied Computing and Informatics, v. 17, n. 1, p. 168–192, 07 2020. ISSN 2634-1964. Disponível em: <https://doi.org/10.1016/j.aci.2018.08.003>. Acesso em: 30 set. 2026.

TREVEIL, M. et al. Introducing MLOps: How to Scale Machine Learning in the Enterprise. O’Reilly Media, 2020. ISBN 9781492083290. Disponível em: <https://books.google.com.br/books?hl=pt-BR&lr=&id=BioMEAAAQBAJ&oi=fnd&pg=PR2&dq=Introducing+MLOps:+How+to+Scale+Machine+Learning+in+the+Enterprise&ots=Gb1oYUtYQ_&sig=MVEgdxhEzaNYcuxunSvZNW0Twqo&redir_esc=y#v=onepage&q=Introducing%20MLOps%3A%20How%20to%20Scale%20Machine%20Learning%20in%20the%20Enterprise&f=false>. Acesso em: 11 ago. 2026.

UGWUEZE, V.; CHUKWUNWEIKE, J. Continuous integration and deployment strategies for streamlined devops in software engineering and application delivery. International Journal of Computer Applications Technology and Research, v. 14, n. 1, p. 1–24, 01 2025. Disponível em: <https://www.researchgate.net/publication/387601097_Continuous_Integration_and_Deployment_Strategies_for_Streamlined_DevOps_in_Software_Engineering_and_Application_Delivery>. Acesso em: 17 set. 2026.

UZUNOVA, N.; PAVLIč, L.; BERANIč, T. Quality gates in software development: Concepts, definition and tools. In: PROCEEDINGS OF THE ELEVENTH WORKSHOP ON SOFTWARE QUALITY ANALYSIS, MONITORING, IMPROVEMENT, AND APPLICATIONS (SQAMIA 2024). 3845 de CEUR Workshop Proceedings., 2024, Novi Sad, Serbia. Anais [...] Novi Sad, Serbia: CEUR-WS.org, 2024. Disponível em: <https://ceur-ws.org/Vol-3845/paper06.pdf>. Acesso em: 9 set. 2026.

VASIKARLA, R. Automating yaml encryption and secure access with ephemeral credentials. Journal of International Crisis and Risk Communication Research, v. 8, n. S12, p. 370–378, 12 2025. Disponível em: <https://www.researchgate.net/publication/399203524_Automating_YAML_Encryption_And_Secure_Access_With_Ephemeral_Credentials>. Acesso em: 22 set. 2026.

VELA, D. et al. Temporal quality degradation in ai models. Sci Rep, v. 12, n. 1, p. 11654, 2022. Disponível em: <https://www.nature.com/articles/s41598-022-15245-z>. Acesso em: 23 set. 2026.

VENKATESAN, K.; KUMAR, D. R. Ci/cd pipelines for model training: Reducing turnaround time in offline model training with hive and spark. Journal of Quantum Science and Technology, v. 2, n. 1, p. Jan(416–445), Jan. 2025. Disponível em: <https://jqst.org/index.php/j/article/view/171>. Acesso em: 2 set. 2026.
