# TI — arquitetura e engenharia de software — subitens canônicos

Índice e critérios · CSV · JSON

Objetivos de estudo e critérios propostos de verificação. Referência disponível não significa unidade didática pronta nem conhecimento já demonstrado.

| Tema canônico | Subitens |
| --- | ---: |
| TI10 — Padrões de arquitetura e de projeto | 18 |
| TI11 — Qualidade, gerenciamento e manutenção de software | 17 |
| TI12 — Requisitos, processos de software, RUP e UP | 18 |

<a id="ti10"></a>
## TI10 — Padrões de arquitetura e de projeto

Padrões são escolhas com custos, não lista de tecnologias a implantar; microsserviços são comparação conceitual e não ampliam o escopo para nuvem.

<a id="ti10-01"></a>
### TI10-01 — Escala arquitetural e escala de projeto

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir organização do sistema e colaboração local entre objetos.

**Verificação:** Classificar duas decisões e explicar seu alcance.

**Tipo:** comparação. **Apoios recomendados:** nenhum específico registrado. **Relações:** nenhuma adicional registrada.

**Referências:** T07 — Cap. 6, §6.1; cap. 7, §7.1.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti10-02"></a>
### TI10-02 — Arquitetura em camadas

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar responsabilidades e direção de dependências entre camadas.

**Verificação:** Desenhar três camadas e identificar uma dependência que viola a organização declarada.

**Tipo:** conceito. **Apoios recomendados:** nenhum específico registrado. **Relações:** nenhuma adicional registrada.

**Referências:** T07 — Cap. 7, §7.2 e §7.2.1.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti10-03"></a>
### TI10-03 — Model–View–Controller

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Separar estado, apresentação e controle de interação.

**Verificação:** Atribuir responsabilidades de uma funcionalidade a Model, View e Controller.

**Tipo:** aplicação. **Apoios recomendados:** nenhum específico registrado. **Relações:** TI09.

**Referências:** T07 — Cap. 7, §7.3.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti10-04"></a>
### TI10-04 — Monólito e microsserviços

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Comparar unidade de implantação, distribuição e custo de coordenação.

**Verificação:** Justificar uma opção para um cenário sem assumir que distribuição melhora todo sistema.

**Tipo:** comparação. **Apoios recomendados:** nenhum específico registrado. **Relações:** nenhuma adicional registrada.

**Referências:** T07 — Cap. 7, §7.4 e §7.4.2.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti10-05"></a>
### TI10-05 — Arquitetura orientada a mensagens

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Separar envio de mensagem e processamento da ação.

**Verificação:** Desenhar produtores, canal e consumidores e explicar uma consequência do desacoplamento.

**Tipo:** conceito. **Apoios recomendados:** nenhum específico registrado. **Relações:** nenhuma adicional registrada.

**Referências:** T07 — Cap. 7, §7.5.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti10-06"></a>
### TI10-06 — Publish/subscribe

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar publicação de eventos e assinantes independentes.

**Verificação:** Traçar quem recebe um evento e diferenciar de uma chamada direta.

**Tipo:** comparação. **Apoios recomendados:** TI10-05. **Relações:** nenhuma adicional registrada.

**Referências:** T07 — Cap. 7, §7.6.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti10-07"></a>
### TI10-07 — Fábrica

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Separar criação de objeto e cliente que o utiliza.

**Verificação:** Reorganizar a escolha de implementação atrás de uma operação de criação.

**Tipo:** aplicação. **Apoios recomendados:** nenhum específico registrado. **Relações:** TI08.

**Referências:** T07 — Cap. 6, §6.2.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti10-08"></a>
### TI10-08 — Singleton

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar instância controlada e acesso compartilhado às suas limitações.

**Verificação:** Reconhecer um uso de Singleton e explicar um custo para isolamento de testes.

**Tipo:** comparação. **Apoios recomendados:** nenhum específico registrado. **Relações:** TI07.

**Referências:** T07 — Cap. 6, §6.3.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti10-09"></a>
### TI10-09 — Proxy

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Interpor um objeto para controlar acesso ao objeto representado.

**Verificação:** Identificar representante, objeto real e motivo da intermediação.

**Tipo:** conceito. **Apoios recomendados:** nenhum específico registrado. **Relações:** TI08.

**Referências:** T07 — Cap. 6, §6.4.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti10-10"></a>
### TI10-10 — Adapter

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Converter uma interface existente para a interface esperada pelo cliente.

**Verificação:** Desenhar a adaptação sem modificar o cliente nem a classe adaptada.

**Tipo:** aplicação. **Apoios recomendados:** nenhum específico registrado. **Relações:** TI08.

**Referências:** T07 — Cap. 6, §6.5.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti10-11"></a>
### TI10-11 — Facade

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Oferecer entrada simplificada para um conjunto de operações de subsistema.

**Verificação:** Propor fachada que reduza as dependências do cliente.

**Tipo:** aplicação. **Apoios recomendados:** nenhum específico registrado. **Relações:** nenhuma adicional registrada.

**Referências:** T07 — Cap. 6, §6.6.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti10-12"></a>
### TI10-12 — Decorator

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Acrescentar comportamento por composição preservando a interface.

**Verificação:** Traçar dois decoradores e explicar a ordem dos efeitos.

**Tipo:** procedimento. **Apoios recomendados:** TI08-05, TI08-11. **Relações:** TI08.

**Referências:** T07 — Cap. 6, §6.7.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti10-13"></a>
### TI10-13 — Strategy

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Encapsular alternativas de algoritmo que compartilham contrato.

**Verificação:** Trocar um algoritmo sem alterar o cliente que depende do contrato.

**Tipo:** aplicação. **Apoios recomendados:** nenhum específico registrado. **Relações:** TI08.

**Referências:** T07 — Cap. 6, §6.8.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti10-14"></a>
### TI10-14 — Observer

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar mudança de estado e notificação de observadores.

**Verificação:** Traçar inscrição, notificação e retirada de um observador.

**Tipo:** procedimento. **Apoios recomendados:** nenhum específico registrado. **Relações:** nenhuma adicional registrada.

**Referências:** T07 — Cap. 6, §6.9.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti10-15"></a>
### TI10-15 — Template Method

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Separar esqueleto fixo de algoritmo e passos especializados.

**Verificação:** Identificar quais passos uma subclasse pode variar.

**Tipo:** conceito. **Apoios recomendados:** TI08-07, TI08-08. **Relações:** TI08.

**Referências:** T07 — Cap. 6, §6.10.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti10-16"></a>
### TI10-16 — Visitor

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Separar operação sobre uma estrutura e classes dos elementos visitados.

**Verificação:** Identificar a troca entre adicionar operações e adicionar tipos de elemento.

**Tipo:** comparação. **Apoios recomendados:** nenhum específico registrado. **Relações:** TI08.

**Referências:** T07 — Cap. 6, §6.11.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti10-17"></a>
### TI10-17 — Padrões semelhantes e intenção

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir Adapter, Facade, Proxy e Decorator pelo problema resolvido.

**Verificação:** Escolher o padrão adequado em quatro cenários e rejeitar um parecido.

**Tipo:** comparação. **Apoios recomendados:** TI10-09, TI10-10, TI10-11, TI10-12. **Relações:** nenhuma adicional registrada.

**Referências:** T07 — Cap. 6, §§6.4–6.7.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti10-18"></a>
### TI10-18 — Adequação e excesso de padrões

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar necessidade concreta e custo adicional de abstração.

**Verificação:** Justificar manter uma solução simples quando o padrão não resolve variação real.

**Tipo:** aplicação. **Apoios recomendados:** TI10-01. **Relações:** nenhuma adicional registrada.

**Referências:** T07 — Cap. 6, §6.13; cap. 7, §7.8.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.


<a id="ti11"></a>
## TI11 — Qualidade, gerenciamento e manutenção de software

Recortes de qualidade, decisão de gestão e evolução do software; métricas não são metas universais e a taxonomia de manutenção de 2026 não é regra histórica da banca.

<a id="ti11-01"></a>
### TI11-01 — Qualidade de produto e de processo

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir propriedade observada no software e prática usada para produzi-lo.

**Verificação:** Classificar evidências de qualidade sem tratar processo seguido como prova de ausência de falhas.

**Tipo:** comparação. **Apoios recomendados:** nenhum específico registrado. **Relações:** nenhuma adicional registrada.

**Referências:** T07 — Caps. 5 e 8 são referências; sequência específica de qualidade de produto/processo a localizar.

**Condição da fonte:** Material específico pendente.

<a id="ti11-02"></a>
### TI11-02 — Atributos de qualidade e conflitos

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar desempenho, segurança, usabilidade e manutenibilidade a critérios observáveis.

**Verificação:** Reformular uma expectativa vaga em critério verificável e apontar uma troca possível.

**Tipo:** aplicação. **Apoios recomendados:** nenhum específico registrado. **Relações:** TI21.

**Referências:** T07 — Cap. 8, §8.10.4, Testes de Requisitos Não-Funcionais.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti11-03"></a>
### TI11-03 — Coesão e acoplamento na qualidade interna

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar organização de responsabilidades e dependências à mudança do código.

**Verificação:** Comparar dois desenhos e justificar qual reduz propagação de mudanças.

**Tipo:** comparação. **Apoios recomendados:** nenhum específico registrado. **Relações:** TI08.

**Referências:** T07 — Cap. 5, §§5.4–5.5.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti11-04"></a>
### TI11-04 — Métricas de código e seus limites

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar tamanho, complexidade e dependências a indícios de risco.

**Verificação:** Interpretar uma métrica sem concluir qualidade apenas pelo número.

**Tipo:** procedimento. **Apoios recomendados:** nenhum específico registrado. **Relações:** nenhuma adicional registrada.

**Referências:** T07 — Cap. 5, §5.7 e subseções.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti11-05"></a>
### TI11-05 — Verificação e validação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Separar conformidade com especificação e adequação à necessidade.

**Verificação:** Classificar uma atividade de avaliação justificando a pergunta que ela responde.

**Tipo:** comparação. **Apoios recomendados:** nenhum específico registrado. **Relações:** TI07, TI12.

**Referências:** T07 — Cap. 8 é referência de teste; leitura dirigida sobre a distinção a localizar.

**Condição da fonte:** Material específico pendente.

<a id="ti11-06"></a>
### TI11-06 — Garantia de qualidade e estratégia de testes

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Combinar prevenção, revisão e execução de testes no ciclo de desenvolvimento.

**Verificação:** Propor evidências diferentes para um defeito de requisito e um de implementação.

**Tipo:** aplicação. **Apoios recomendados:** nenhum específico registrado. **Relações:** TI07.

**Referências:** T07 — Cap. 8, testes; escopo de garantia de qualidade requer complemento.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti11-07"></a>
### TI11-07 — Escopo, entregas e decomposição do trabalho

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar objetivo de projeto a entregas controláveis.

**Verificação:** Identificar uma atividade sem entrega definida e reformulá-la.

**Tipo:** procedimento. **Apoios recomendados:** nenhum específico registrado. **Relações:** nenhuma adicional registrada.

**Referências:** T09 — Project Management, p. 13 impressa; conferir aprofundamento para decomposição.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti11-08"></a>
### TI11-08 — Estimativas, dependências e planejamento

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Separar estimativa de duração, ordem de trabalho e compromisso.

**Verificação:** Montar sequência de entregas com uma dependência e explicitar a incerteza.

**Tipo:** procedimento. **Apoios recomendados:** TI11-07. **Relações:** nenhuma adicional registrada.

**Referências:** T09 — Project Management, p. 13 impressa; referência geral, aprofundamento a localizar.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti11-09"></a>
### TI11-09 — Riscos e acompanhamento do projeto

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar incerteza, impacto, ação preventiva e sinal de acompanhamento.

**Verificação:** Registrar risco de projeto e diferenciar de um problema já ocorrido.

**Tipo:** procedimento. **Apoios recomendados:** TI11-07. **Relações:** TI22.

**Referências:** T09 — Project Management, p. 13 impressa; risco de projeto não equivale à norma de risco de segurança.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti11-10"></a>
### TI11-10 — Controle de configuração e mudanças

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar versões, linhas de base e avaliação de pedidos de mudança.

**Verificação:** Explicar como rastrear qual alteração entrou numa versão e por qual decisão.

**Tipo:** procedimento. **Apoios recomendados:** nenhum específico registrado. **Relações:** nenhuma adicional registrada.

**Referências:** T09 — Configuration and Change Management; localizar a seção no whitepaper antes da leitura dirigida.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti11-11"></a>
### TI11-11 — Manutenção corretiva

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar defeito observado e alteração que restaura comportamento esperado.

**Verificação:** Classificar uma demanda corretiva e definir evidência de correção.

**Tipo:** conceito. **Apoios recomendados:** nenhum específico registrado. **Relações:** TI07.

**Referências:** T08 — Cap. 1, §§1.2 e 1.5; conferir a classificação empregada.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti11-12"></a>
### TI11-12 — Manutenção adaptativa

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar alteração do ambiente e necessidade de compatibilidade.

**Verificação:** Distinguir adaptação de ambiente de correção de um erro preexistente.

**Tipo:** comparação. **Apoios recomendados:** TI11-11. **Relações:** nenhuma adicional registrada.

**Referências:** T08 — Cap. 1, tipos de manutenção; localizar o trecho específico.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti11-13"></a>
### TI11-13 — Manutenção perfectiva e preventiva

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Separar melhoria de capacidade e redução de risco futuro de manutenção.

**Verificação:** Classificar dois pedidos e justificar situações em que categorias se sobrepõem.

**Tipo:** comparação. **Apoios recomendados:** TI11-11. **Relações:** nenhuma adicional registrada.

**Referências:** T08 — Cap. 1, tipos de manutenção; localizar o trecho específico.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti11-14"></a>
### TI11-14 — Compreensão de código e análise de impacto

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar dependências e comportamento afetado por uma alteração.

**Verificação:** Mapear componentes possivelmente afetados antes de editar um trecho.

**Tipo:** procedimento. **Apoios recomendados:** nenhum específico registrado. **Relações:** TI08.

**Referências:** T08 — Caps. 1 e 5, referência do tema; leitura específica de análise de impacto a localizar.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti11-15"></a>
### TI11-15 — Refactoring e preservação de comportamento

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir reorganização interna de mudança funcional.

**Verificação:** Descrever uma refatoração e o comportamento que deve permanecer observável.

**Tipo:** procedimento. **Apoios recomendados:** nenhum específico registrado. **Relações:** TI07.

**Referências:** T07 — Cap. 9, §§9.1–9.3.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti11-16"></a>
### TI11-16 — Code smells e escolha de refatoração

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar um indício de problema à transformação adequada.

**Verificação:** Associar código duplicado ou método longo a uma refatoração justificável.

**Tipo:** aplicação. **Apoios recomendados:** TI11-15. **Relações:** nenhuma adicional registrada.

**Referências:** T07 — Cap. 9, §9.5 e §9.2.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti11-17"></a>
### TI11-17 — Correção, regressão e decisão de liberação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar alteração de manutenção às evidências necessárias antes da entrega.

**Verificação:** Explicar quais testes e verificações são afetados por uma mudança específica.

**Tipo:** aplicação. **Apoios recomendados:** TI11-14, TI11-15. **Relações:** TI07.

**Referências:** T08 — Caps. 5–6, bugs e depuração; combinar com T07, cap. 8.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.


<a id="ti12"></a>
## TI12 — Requisitos, processos de software, RUP e UP

Distingue práticas gerais, UP e a realização RUP; não tratar nomes de fases como sequência rígida nem exigir cerimônias de uma ferramenta.

<a id="ti12-01"></a>
### TI12-01 — Necessidade, requisito e solução

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Separar problema a resolver de decisão de implementação.

**Verificação:** Reformular uma solução prematura como necessidade ou requisito verificável.

**Tipo:** comparação. **Apoios recomendados:** nenhum específico registrado. **Relações:** nenhuma adicional registrada.

**Referências:** T07 — Cap. 3, §§3.1–3.2.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti12-02"></a>
### TI12-02 — Requisitos funcionais e não funcionais

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir serviço oferecido e condição de qualidade ou restrição.

**Verificação:** Classificar requisitos de um sistema e justificar casos ambíguos.

**Tipo:** comparação. **Apoios recomendados:** TI12-01. **Relações:** nenhuma adicional registrada.

**Referências:** T07 — Cap. 3, §§3.1–3.2; conferir exemplos da classificação.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti12-03"></a>
### TI12-03 — Elicitação e partes interessadas

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar fontes de informação a perspectivas e conflitos de necessidade.

**Verificação:** Escolher fontes e perguntas para esclarecer um requisito incompleto.

**Tipo:** procedimento. **Apoios recomendados:** TI12-01. **Relações:** nenhuma adicional registrada.

**Referências:** T07 — Cap. 3, §3.2, Engenharia de Requisitos; aprofundamento a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti12-04"></a>
### TI12-04 — Análise, conflitos e priorização de requisitos

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Detectar incompatibilidade, redundância e dependência entre requisitos.

**Verificação:** Resolver um conflito declarando o critério e a decisão necessária.

**Tipo:** procedimento. **Apoios recomendados:** TI12-02, TI12-03. **Relações:** nenhuma adicional registrada.

**Referências:** T07 — Cap. 3, §3.2, referência geral; método específico de priorização a selecionar.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti12-05"></a>
### TI12-05 — Especificação, ambiguidade e verificabilidade

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Escrever requisitos com condições observáveis e termos consistentes.

**Verificação:** Reescrever um requisito ambíguo e indicar como será verificado.

**Tipo:** procedimento. **Apoios recomendados:** TI12-02. **Relações:** nenhuma adicional registrada.

**Referências:** T07 — Cap. 3, §§3.2–3.4.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti12-06"></a>
### TI12-06 — Casos de uso e atores

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Descrever interação orientada a objetivo, fluxo principal e alternativas.

**Verificação:** Escrever um caso de uso curto com ator, objetivo e exceção.

**Tipo:** procedimento. **Apoios recomendados:** TI12-01. **Relações:** nenhuma adicional registrada.

**Referências:** T07 — Cap. 3, §3.4 e §3.4.1.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti12-07"></a>
### TI12-07 — Histórias de usuário e critérios de aceitação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar necessidade do usuário e condições de aceitação verificáveis.

**Verificação:** Escrever uma história e critérios que cubram sucesso e rejeição.

**Tipo:** procedimento. **Apoios recomendados:** TI12-05. **Relações:** nenhuma adicional registrada.

**Referências:** T07 — Cap. 3, §3.3; localizar o tratamento específico de critérios de aceitação.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti12-08"></a>
### TI12-08 — Validação, rastreabilidade e mudança de requisito

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar necessidade, requisito, solução e teste ao longo de alterações.

**Verificação:** Rastrear o impacto de um requisito alterado sobre um exemplo de teste.

**Tipo:** procedimento. **Apoios recomendados:** TI12-05. **Relações:** TI11, TI07.

**Referências:** T07 — Cap. 3, §3.2; rastreabilidade detalhada a complementar.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti12-09"></a>
### TI12-09 — Atividades e modelos de processo

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Separar atividade, papel, artefato e organização temporal do desenvolvimento.

**Verificação:** Comparar um ciclo sequencial e um iterativo sem confundir atividade com fase.

**Tipo:** comparação. **Apoios recomendados:** nenhum específico registrado. **Relações:** nenhuma adicional registrada.

**Referências:** T07 — Cap. 2, §2.1 e §2.7.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti12-10"></a>
### TI12-10 — Iteração e incremento

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir repetição de atividades e crescimento do produto entregue.

**Verificação:** Classificar um ciclo que produz apenas aprendizado e outro que entrega funcionalidade.

**Tipo:** comparação. **Apoios recomendados:** TI12-09. **Relações:** nenhuma adicional registrada.

**Referências:** T09 — Phases and Iterations e Iterations, pp. 3–7 impressas.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti12-11"></a>
### TI12-11 — Processos ágeis e adaptação do processo

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar valores de colaboração e feedback às práticas de um processo.

**Verificação:** Explicar como uma prática de Scrum, XP ou Kanban apoia feedback sem tratá-los como sinônimos.

**Tipo:** comparação. **Apoios recomendados:** TI12-09. **Relações:** nenhuma adicional registrada.

**Referências:** T07 — Cap. 2, §§2.2–2.7; recorte conceitual, sem exigir implantação completa.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti12-12"></a>
### TI12-12 — UP: casos de uso, arquitetura e risco

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Reconhecer as características gerais associadas ao Processo Unificado.

**Verificação:** Explicar como caso de uso, arquitetura e risco orientam escolhas de uma iteração.

**Tipo:** conceito. **Apoios recomendados:** TI12-06, TI12-09. **Relações:** TI10.

**Referências:** T09 — Whitepaper é sobre RUP; fonte específica para UP geral ainda a localizar.

**Condição da fonte:** Material específico pendente.

<a id="ti12-13"></a>
### TI12-13 — RUP versus UP e adaptação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Separar o arcabouço geral e a concretização documentada pela Rational.

**Verificação:** Comparar UP e RUP sem atribuir a ambos toda ferramenta ou prática comercial do RUP.

**Tipo:** comparação. **Apoios recomendados:** TI12-12. **Relações:** nenhuma adicional registrada.

**Referências:** T09 — What is the Rational Unified Process?; comparação explícita UP/RUP requer complemento.

**Condição da fonte:** Material específico pendente.

<a id="ti12-14"></a>
### TI12-14 — RUP: dimensões, disciplinas e iterações

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar tempo e conjunto de atividades que variam de intensidade.

**Verificação:** Ler um diagrama RUP sem restringir requisitos a uma única fase.

**Tipo:** conceito. **Apoios recomendados:** TI12-10. **Relações:** nenhuma adicional registrada.

**Referências:** T09 — Process Overview, Two Dimensions e Static Structure of the Process.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti12-15"></a>
### TI12-15 — RUP: concepção e escopo de viabilidade

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar Inception a objetivos, delimitação e justificativa inicial do projeto.

**Verificação:** Distinguir resultado esperado da concepção de implementação completa.

**Tipo:** conceito. **Apoios recomendados:** TI12-14. **Relações:** nenhuma adicional registrada.

**Referências:** T09 — Inception Phase, p. 4 impressa.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti12-16"></a>
### TI12-16 — RUP: elaboração e riscos arquiteturais

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar Elaboration à base arquitetural e redução dos riscos relevantes.

**Verificação:** Identificar uma evidência coerente de avanço da elaboração.

**Tipo:** conceito. **Apoios recomendados:** TI12-14. **Relações:** TI10.

**Referências:** T09 — Elaboration Phase, pp. 4–5 impressas.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti12-17"></a>
### TI12-17 — RUP: construção e transição

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Separar desenvolvimento do produto e sua disponibilização aos usuários.

**Verificação:** Classificar atividades e resultados entre Construction e Transition.

**Tipo:** comparação. **Apoios recomendados:** TI12-14. **Relações:** nenhuma adicional registrada.

**Referências:** T09 — Construction Phase e Transition Phase, p. 6 impressa.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti12-18"></a>
### TI12-18 — RUP: práticas e produtos de trabalho

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar requisitos, arquitetura, qualidade e mudanças aos artefatos e responsabilidades.

**Verificação:** Vincular uma prática do RUP a um produto de trabalho sem impor lista universal de documentos.

**Tipo:** aplicação. **Apoios recomendados:** TI12-14. **Relações:** TI11.

**Referências:** T09 — Effective Deployment of 6 Best Practices e Static Structure of the Process.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.
