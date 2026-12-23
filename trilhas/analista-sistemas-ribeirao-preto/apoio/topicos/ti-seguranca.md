# TI — segurança da informação — subitens canônicos

Índice e critérios · CSV · JSON

Objetivos de estudo e critérios propostos de verificação. Referência disponível não significa unidade didática pronta nem conhecimento já demonstrado.

| Tema canônico | Subitens |
| --- | ---: |
| TI21 — Confidencialidade, disponibilidade, integridade, irretratabilidade e política de segurança | 10 |
| TI22 — Plano de Continuidade de Negócios e Gestão de Riscos | 14 |
| TI23 — ABNT NBR ISO/IEC 27001:2013, 27002:2013 e 27005:2011 | 21 |
| TI24 — Vírus, worm, cavalo de Troia, spyware, adware, keylogger, backdoor e rootkit | 12 |
| TI25 — Criptografia assimétrica/simétrica, certificados, assinaturas e hashes | 14 |
| TI26 — Controle de acesso: autenticação, autorização, auditoria e RBAC | 12 |
| TI27 — Autenticação forte com múltiplos fatores e single sign-on | 12 |
| TI28 — DoS/DDoS, IDS e IPS | 12 |
| TI29 — Comunicação segura: SSL/TLS | 12 |

<a id="ti21"></a>
## TI21 — Confidencialidade, disponibilidade, integridade, irretratabilidade e política de segurança

Princípios e política de segurança em exemplos conceituais; formulações específicas das normas são tratadas em TI23 e não inferidas da cartilha.

<a id="ti21-01"></a>
### TI21-01 — Ativos, informação e objetivos de proteção

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Reconhecer informação, suportes e serviços como objetos de proteção ao formular um problema de segurança.

**Verificação:** Identificar o ativo e o objetivo de proteção em três situações fictícias.

**Tipo:** conceito. **Apoios recomendados:** nenhum específico registrado. **Relações:** TI22.

**Referências:** T13 — §7.1, política e mecanismos de segurança; terminologia específica a aprofundar.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti21-02"></a>
### TI21-02 — Confidencialidade

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar acesso autorizado e exposição indevida de informação sem confundir sigilo com integridade.

**Verificação:** Classificar um vazamento de dados e indicar qual propriedade foi diretamente afetada.

**Tipo:** conceito. **Apoios recomendados:** TI21-01. **Relações:** TI26.

**Referências:** T13 — §7.1, política e mecanismos de segurança; terminologia específica a aprofundar.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti21-03"></a>
### TI21-03 — Integridade

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir preservação contra modificação indevida de mera possibilidade de acesso ao dado.

**Verificação:** Analisar uma alteração não autorizada e explicar por que disponibilidade não compensa a falha.

**Tipo:** conceito. **Apoios recomendados:** TI21-01. **Relações:** TI25.

**Referências:** T13 — §7.1, política e mecanismos de segurança; terminologia específica a aprofundar.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti21-04"></a>
### TI21-04 — Disponibilidade

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar acesso utilizável no momento necessário com interrupção, saturação e recuperação.

**Verificação:** Explicar como um serviço com dados intactos pode apresentar incidente de disponibilidade.

**Tipo:** conceito. **Apoios recomendados:** TI21-01. **Relações:** TI22, TI28.

**Referências:** T13 — §7.1, política e mecanismos de segurança; terminologia específica a aprofundar.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti21-05"></a>
### TI21-05 — Irretratabilidade e evidências

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Compreender não repúdio como exigência de evidência de autoria ou participação, distinta de sigilo.

**Verificação:** Distinguir uma prova de origem de uma mensagem cifrada sem evidência suficiente de autoria.

**Tipo:** comparação. **Apoios recomendados:** TI21-01. **Relações:** TI25.

**Referências:** T13 — §7.1, política e mecanismos de segurança; terminologia específica a aprofundar.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti21-06"></a>
### TI21-06 — Autenticidade e identificação da origem

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar confiança na origem com verificação de identidade sem tomar identificação declarada como prova.

**Verificação:** Explicar a diferença entre afirmar um remetente e autenticar essa afirmação.

**Tipo:** conceito. **Apoios recomendados:** TI21-01. **Relações:** TI26.

**Referências:** T13 — §7.1, política e mecanismos de segurança; terminologia específica a aprofundar.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti21-07"></a>
### TI21-07 — Propriedades combinadas em incidentes

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Reconhecer que um mesmo incidente pode afetar confidencialidade, integridade e disponibilidade.

**Verificação:** Analisar um caso fictício e justificar cada propriedade comprometida com evidência distinta.

**Tipo:** aplicação. **Apoios recomendados:** TI21-02, TI21-03, TI21-04. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — §7.1, política e mecanismos de segurança; terminologia específica a aprofundar.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti21-08"></a>
### TI21-08 — Política, norma interna e procedimento

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir diretriz organizacional, regra detalhada e passo operacional para aplicar uma medida.

**Verificação:** Classificar três documentos curtos e corrigir uma diretriz sem responsabilidade definida.

**Tipo:** comparação. **Apoios recomendados:** TI21-01. **Relações:** TI23.

**Referências:** T13 — §7.1, política e mecanismos de segurança; terminologia específica a aprofundar.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti21-09"></a>
### TI21-09 — Papéis, responsabilidades e cumprimento

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar responsabilidades por aprovação, execução e acompanhamento da política.

**Verificação:** Montar uma atribuição de responsabilidades para concessão e revisão de acesso fictícias.

**Tipo:** aplicação. **Apoios recomendados:** TI21-08. **Relações:** TI26.

**Referências:** T13 — §7.1, política e mecanismos de segurança; terminologia específica a aprofundar.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti21-10"></a>
### TI21-10 — Política, controle e revisão

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Traduzir uma diretriz em controle verificável e definir que mudança pode exigir revisão.

**Verificação:** Propor um controle e uma evidência de atendimento para uma regra de proteção fornecida.

**Tipo:** aplicação. **Apoios recomendados:** TI21-08, TI21-09. **Relações:** TI22.

**Referências:** T13 — §7.1, política e mecanismos de segurança; terminologia específica a aprofundar.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.


<a id="ti22"></a>
## TI22 — Plano de Continuidade de Negócios e Gestão de Riscos

Continuidade de negócios e risco com fundamentos NIST; SP800-34 trata contingência de sistemas e não equivale integralmente ao PCN ou à ISO27005.

<a id="ti22-01"></a>
### TI22-01 — Continuidade, contingência e recuperação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir continuidade do serviço de negócio, contingência de sistemas e recuperação após desastre.

**Verificação:** Relacionar três planos fictícios ao objetivo e à abrangência de cada um.

**Tipo:** comparação. **Apoios recomendados:** TI21-04. **Relações:** nenhuma adicional registrada.

**Referências:** T14 — SP800-34 Rev.1, §§2.2 e 3: conceitos e processo de planejamento; T15 — SP800-30 Rev.1, §§2–3: avaliação de riscos.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti22-02"></a>
### TI22-02 — Processos críticos e dependências

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Identificar processos, pessoas, dados, instalações e fornecedores necessários para manter um serviço.

**Verificação:** Desenhar as dependências de um serviço fictício e localizar um ponto de interrupção relevante.

**Tipo:** aplicação. **Apoios recomendados:** TI22-01. **Relações:** nenhuma adicional registrada.

**Referências:** T14 — SP800-34 Rev.1, §§2.2 e 3: conceitos e processo de planejamento; T15 — SP800-30 Rev.1, §§2–3: avaliação de riscos.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti22-03"></a>
### TI22-03 — Análise de impacto no negócio

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar interrupção, evolução dos impactos e prioridades de recuperação na BIA.

**Verificação:** Ordenar processos por impacto e justificar por que o mais visível pode não ser o mais crítico.

**Tipo:** procedimento. **Apoios recomendados:** TI22-02. **Relações:** nenhuma adicional registrada.

**Referências:** T14 — SP800-34 Rev.1, §§2.2 e 3: conceitos e processo de planejamento; T15 — SP800-30 Rev.1, §§2–3: avaliação de riscos.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti22-04"></a>
### TI22-04 — RTO, RPO e tolerância à interrupção

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir tempo-alvo de recuperação, perda de dados tolerada e limite de interrupção do negócio.

**Verificação:** Escolher parâmetros coerentes num cenário e apontar uma combinação contraditória.

**Tipo:** comparação. **Apoios recomendados:** TI22-03. **Relações:** nenhuma adicional registrada.

**Referências:** T14 — SP800-34 Rev.1, §§2.2 e 3: conceitos e processo de planejamento; T15 — SP800-30 Rev.1, §§2–3: avaliação de riscos.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti22-05"></a>
### TI22-05 — Estratégias de continuidade

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Comparar alternativas de trabalho, redundância e recuperação conforme dependências e impactos.

**Verificação:** Selecionar uma estratégia para um serviço fictício e explicar limitações e recursos necessários.

**Tipo:** aplicação. **Apoios recomendados:** TI22-02, TI22-04. **Relações:** nenhuma adicional registrada.

**Referências:** T14 — SP800-34 Rev.1, §§2.2 e 3: conceitos e processo de planejamento; T15 — SP800-30 Rev.1, §§2–3: avaliação de riscos.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti22-06"></a>
### TI22-06 — Ativação, comunicação e retorno

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar critérios de ativação, responsabilidades, comunicação e retorno à operação normal.

**Verificação:** Ordenar ações de um plano fictício incluindo a decisão de encerrar a contingência.

**Tipo:** procedimento. **Apoios recomendados:** TI22-05. **Relações:** nenhuma adicional registrada.

**Referências:** T14 — SP800-34 Rev.1, §§2.2 e 3: conceitos e processo de planejamento; T15 — SP800-30 Rev.1, §§2–3: avaliação de riscos.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti22-07"></a>
### TI22-07 — Exercícios e manutenção do plano

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir revisão documental, teste técnico e exercício de continuidade e registrar aprendizado.

**Verificação:** Descrever como um exercício pode revelar uma dependência omitida e exigir atualização do plano.

**Tipo:** aplicação. **Apoios recomendados:** TI22-06. **Relações:** nenhuma adicional registrada.

**Referências:** T14 — SP800-34 Rev.1, §§2.2 e 3: conceitos e processo de planejamento; T15 — SP800-30 Rev.1, §§2–3: avaliação de riscos.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti22-08"></a>
### TI22-08 — Contexto e critérios de risco

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Delimitar ativos, escopo e critérios antes de estimar riscos de segurança.

**Verificação:** Definir uma escala simples de impacto e probabilidade para um cenário delimitado.

**Tipo:** procedimento. **Apoios recomendados:** TI21-01. **Relações:** nenhuma adicional registrada.

**Referências:** T14 — SP800-34 Rev.1, §§2.2 e 3: conceitos e processo de planejamento; T15 — SP800-30 Rev.1, §§2–3: avaliação de riscos.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti22-09"></a>
### TI22-09 — Ameaça, vulnerabilidade e evento

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir agente ou evento ameaçador de fraqueza explorável e do efeito produzido.

**Verificação:** Decompor um cenário em ameaça, vulnerabilidade, evento e consequência sem tratá-los como sinônimos.

**Tipo:** comparação. **Apoios recomendados:** TI22-08. **Relações:** nenhuma adicional registrada.

**Referências:** T14 — SP800-34 Rev.1, §§2.2 e 3: conceitos e processo de planejamento; T15 — SP800-30 Rev.1, §§2–3: avaliação de riscos.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti22-10"></a>
### TI22-10 — Probabilidade e impacto

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar chance de ocorrência e magnitude da consequência respeitando incerteza e hipóteses.

**Verificação:** Comparar riscos qualitativamente e justificar por que números sem base não tornam a análise precisa.

**Tipo:** procedimento. **Apoios recomendados:** TI22-09. **Relações:** nenhuma adicional registrada.

**Referências:** T14 — SP800-34 Rev.1, §§2.2 e 3: conceitos e processo de planejamento; T15 — SP800-30 Rev.1, §§2–3: avaliação de riscos.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti22-11"></a>
### TI22-11 — Controles existentes e risco residual

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Analisar como um controle altera a exposição e que risco permanece depois do tratamento.

**Verificação:** Reavaliar um cenário com uma proteção adicional e identificar o risco que ela não reduz.

**Tipo:** aplicação. **Apoios recomendados:** TI22-10. **Relações:** TI21-10.

**Referências:** T14 — SP800-34 Rev.1, §§2.2 e 3: conceitos e processo de planejamento; T15 — SP800-30 Rev.1, §§2–3: avaliação de riscos.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti22-12"></a>
### TI22-12 — Avaliação e priorização de riscos

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Comparar riscos estimados com critérios para definir prioridade e necessidade de ação.

**Verificação:** Ordenar quatro riscos com critérios fornecidos e explicitar um conflito entre custo e impacto.

**Tipo:** procedimento. **Apoios recomendados:** TI22-08, TI22-10. **Relações:** nenhuma adicional registrada.

**Referências:** T14 — SP800-34 Rev.1, §§2.2 e 3: conceitos e processo de planejamento; T15 — SP800-30 Rev.1, §§2–3: avaliação de riscos.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti22-13"></a>
### TI22-13 — Respostas e aceitação de riscos

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir reduzir, evitar, compartilhar ou aceitar riscos sem supor que transferência elimina responsabilidade.

**Verificação:** Selecionar uma resposta para cada cenário e justificar quem deve aceitar o risco remanescente.

**Tipo:** comparação. **Apoios recomendados:** TI22-11, TI22-12. **Relações:** TI23.

**Referências:** T14 — SP800-34 Rev.1, §§2.2 e 3: conceitos e processo de planejamento; T15 — SP800-30 Rev.1, §§2–3: avaliação de riscos.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti22-14"></a>
### TI22-14 — Comunicação, monitoramento e revisão

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar registro, comunicação e reavaliação de riscos com mudanças em ativos ou ameaças.

**Verificação:** Indicar que evento exige revisar uma avaliação anterior e quais dados atualizar.

**Tipo:** aplicação. **Apoios recomendados:** TI22-13. **Relações:** nenhuma adicional registrada.

**Referências:** T14 — SP800-34 Rev.1, §§2.2 e 3: conceitos e processo de planejamento; T15 — SP800-30 Rev.1, §§2–3: avaliação de riscos.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.


<a id="ti23"></a>
## TI23 — ABNT NBR ISO/IEC 27001:2013, 27002:2013 e 27005:2011

Roteiro proposto de investigação, ainda sujeito à leitura das ABNT NBR nas edições 27001:2013, 27002:2013 e 27005:2011; catálogos ISO confirmam identidade geral, mas não substituem os textos ABNT. Todos os subitens permanecem com edição pendente, sem atribuir cláusulas, quantidade de controles ou redação de versões posteriores.

<a id="ti23-01"></a>
### TI23-01 — 27001:2013 — finalidade e alcance do SGSI

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Investigar como a edição exigida delimita o sistema de gestão e o contexto da organização.

**Verificação:** Após acesso licenciado, registrar a passagem que define a abrangência e exemplificar um limite de escopo.

**Tipo:** conceito. **Apoios recomendados:** TI21. **Relações:** TI22.

**Referências:** N01 — Catálogos históricos ISO correspondentes; localizar no texto ABNT licenciado da edição indicada antes de elaborar gabaritos.

**Condição da fonte:** Edição ou redação aplicável pendente de conferência.

<a id="ti23-02"></a>
### TI23-02 — 27001:2013 — direção, política e responsabilidades

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Investigar as responsabilidades de liderança e sua relação com a política de segurança na edição exigida.

**Verificação:** Após acesso licenciado, relacionar responsabilidades a evidências organizacionais sem misturar versões.

**Tipo:** conceito. **Apoios recomendados:** TI21-08. **Relações:** nenhuma adicional registrada.

**Referências:** N01 — Catálogos históricos ISO correspondentes; localizar no texto ABNT licenciado da edição indicada antes de elaborar gabaritos.

**Condição da fonte:** Edição ou redação aplicável pendente de conferência.

<a id="ti23-03"></a>
### TI23-03 — 27001:2013 — planejamento e riscos

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Investigar a relação entre planejamento do SGSI, avaliação de riscos e objetivos de segurança.

**Verificação:** Após acesso licenciado, localizar os requisitos pertinentes e explicar a ligação entre risco e objetivo.

**Tipo:** procedimento. **Apoios recomendados:** TI22. **Relações:** TI23-16.

**Referências:** N01 — Catálogos históricos ISO correspondentes; localizar no texto ABNT licenciado da edição indicada antes de elaborar gabaritos.

**Condição da fonte:** Edição ou redação aplicável pendente de conferência.

<a id="ti23-04"></a>
### TI23-04 — 27001:2013 — tratamento e aplicabilidade

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Investigar como tratamento de riscos e justificativa de controles são documentados na edição exigida.

**Verificação:** Após acesso licenciado, explicar uma decisão de aplicabilidade citando o trecho que a fundamenta.

**Tipo:** aplicação. **Apoios recomendados:** TI23-03. **Relações:** TI23-07.

**Referências:** N01 — Catálogos históricos ISO correspondentes; localizar no texto ABNT licenciado da edição indicada antes de elaborar gabaritos.

**Condição da fonte:** Edição ou redação aplicável pendente de conferência.

<a id="ti23-05"></a>
### TI23-05 — 27001:2013 — suporte, documentação e operação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Investigar recursos, competências, informação documentada e execução necessários ao SGSI.

**Verificação:** Após acesso licenciado, distinguir evidência de planejamento de evidência de execução em um cenário.

**Tipo:** comparação. **Apoios recomendados:** TI23-01. **Relações:** nenhuma adicional registrada.

**Referências:** N01 — Catálogos históricos ISO correspondentes; localizar no texto ABNT licenciado da edição indicada antes de elaborar gabaritos.

**Condição da fonte:** Edição ou redação aplicável pendente de conferência.

<a id="ti23-06"></a>
### TI23-06 — 27001:2013 — avaliação e melhoria

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Investigar como monitoramento, auditoria, análise crítica e ações de melhoria se articulam nessa edição.

**Verificação:** Após acesso licenciado, organizar um ciclo de avaliação com os termos efetivamente presentes no texto.

**Tipo:** procedimento. **Apoios recomendados:** TI23-05. **Relações:** nenhuma adicional registrada.

**Referências:** N01 — Catálogos históricos ISO correspondentes; localizar no texto ABNT licenciado da edição indicada antes de elaborar gabaritos.

**Condição da fonte:** Edição ou redação aplicável pendente de conferência.

<a id="ti23-07"></a>
### TI23-07 — 27002:2013 — finalidade e seleção de controles

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Investigar a função das orientações de controles em relação aos requisitos de gestão da 27001.

**Verificação:** Após acesso licenciado, distinguir orientação de implementação de requisito do sistema de gestão.

**Tipo:** comparação. **Apoios recomendados:** TI21. **Relações:** TI23-04.

**Referências:** N01 — Catálogos históricos ISO correspondentes; localizar no texto ABNT licenciado da edição indicada antes de elaborar gabaritos.

**Condição da fonte:** Edição ou redação aplicável pendente de conferência.

<a id="ti23-08"></a>
### TI23-08 — 27002:2013 — organização e pessoas

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Investigar orientações relativas a responsabilidades e segurança nas relações com pessoas.

**Verificação:** Após acesso licenciado, vincular um risco de atribuição ou desligamento ao controle pertinente.

**Tipo:** aplicação. **Apoios recomendados:** TI23-07. **Relações:** nenhuma adicional registrada.

**Referências:** N01 — Catálogos históricos ISO correspondentes; localizar no texto ABNT licenciado da edição indicada antes de elaborar gabaritos.

**Condição da fonte:** Edição ou redação aplicável pendente de conferência.

<a id="ti23-09"></a>
### TI23-09 — 27002:2013 — ativos e classificação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Investigar orientações de identificação, responsabilidade e tratamento de ativos de informação.

**Verificação:** Após acesso licenciado, mapear uma informação e seu tratamento ao trecho aplicável da edição.

**Tipo:** aplicação. **Apoios recomendados:** TI23-07, TI21-01. **Relações:** nenhuma adicional registrada.

**Referências:** N01 — Catálogos históricos ISO correspondentes; localizar no texto ABNT licenciado da edição indicada antes de elaborar gabaritos.

**Condição da fonte:** Edição ou redação aplicável pendente de conferência.

<a id="ti23-10"></a>
### TI23-10 — 27002:2013 — acesso e criptografia

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Investigar orientações sobre concessão de acesso e uso de proteção criptográfica na edição exigida.

**Verificação:** Após acesso licenciado, explicar dois controles e seus limites sem substituir um pelo outro.

**Tipo:** comparação. **Apoios recomendados:** TI26, TI25. **Relações:** nenhuma adicional registrada.

**Referências:** N01 — Catálogos históricos ISO correspondentes; localizar no texto ABNT licenciado da edição indicada antes de elaborar gabaritos.

**Condição da fonte:** Edição ou redação aplicável pendente de conferência.

<a id="ti23-11"></a>
### TI23-11 — 27002:2013 — proteção física e ambiental

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Investigar proteção de instalações e equipamentos conforme o texto da edição exigida.

**Verificação:** Após acesso licenciado, relacionar um cenário de falha física às orientações correspondentes.

**Tipo:** aplicação. **Apoios recomendados:** TI23-07. **Relações:** nenhuma adicional registrada.

**Referências:** N01 — Catálogos históricos ISO correspondentes; localizar no texto ABNT licenciado da edição indicada antes de elaborar gabaritos.

**Condição da fonte:** Edição ou redação aplicável pendente de conferência.

<a id="ti23-12"></a>
### TI23-12 — 27002:2013 — operações e comunicações

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Investigar controles de operação e de comunicação e suas relações com integridade e disponibilidade.

**Verificação:** Após acesso licenciado, organizar os controles pertinentes a um fluxo fictício de informação.

**Tipo:** aplicação. **Apoios recomendados:** TI21, TI23-07. **Relações:** nenhuma adicional registrada.

**Referências:** N01 — Catálogos históricos ISO correspondentes; localizar no texto ABNT licenciado da edição indicada antes de elaborar gabaritos.

**Condição da fonte:** Edição ou redação aplicável pendente de conferência.

<a id="ti23-13"></a>
### TI23-13 — 27002:2013 — aquisição, desenvolvimento e fornecedores

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Investigar como a edição aborda segurança em sistemas e em relações com fornecedores.

**Verificação:** Após acesso licenciado, identificar responsabilidades de segurança num contrato ou ciclo de mudança fictício.

**Tipo:** aplicação. **Apoios recomendados:** TI11, TI23-07. **Relações:** nenhuma adicional registrada.

**Referências:** N01 — Catálogos históricos ISO correspondentes; localizar no texto ABNT licenciado da edição indicada antes de elaborar gabaritos.

**Condição da fonte:** Edição ou redação aplicável pendente de conferência.

<a id="ti23-14"></a>
### TI23-14 — 27002:2013 — incidentes e continuidade

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Investigar orientações de tratamento de incidentes e aspectos de segurança na continuidade.

**Verificação:** Após acesso licenciado, distinguir resposta ao incidente de manutenção do serviço com os termos da edição.

**Tipo:** comparação. **Apoios recomendados:** TI22, TI23-07. **Relações:** nenhuma adicional registrada.

**Referências:** N01 — Catálogos históricos ISO correspondentes; localizar no texto ABNT licenciado da edição indicada antes de elaborar gabaritos.

**Condição da fonte:** Edição ou redação aplicável pendente de conferência.

<a id="ti23-15"></a>
### TI23-15 — 27002:2013 — conformidade e verificação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Investigar orientações sobre atendimento a requisitos e verificação de segurança presentes nessa edição.

**Verificação:** Após acesso licenciado, relacionar uma obrigação identificada à evidência de atendimento correspondente.

**Tipo:** aplicação. **Apoios recomendados:** TI23-07. **Relações:** nenhuma adicional registrada.

**Referências:** N01 — Catálogos históricos ISO correspondentes; localizar no texto ABNT licenciado da edição indicada antes de elaborar gabaritos.

**Condição da fonte:** Edição ou redação aplicável pendente de conferência.

<a id="ti23-16"></a>
### TI23-16 — 27005:2011 — contexto e critérios

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Investigar a definição de escopo, contexto e critérios para gestão de riscos na edição exigida.

**Verificação:** Após acesso licenciado, registrar os critérios exigidos pelo texto sem importá-los automaticamente do NIST.

**Tipo:** procedimento. **Apoios recomendados:** TI22. **Relações:** TI23-03.

**Referências:** N01 — Catálogos históricos ISO correspondentes; localizar no texto ABNT licenciado da edição indicada antes de elaborar gabaritos.

**Condição da fonte:** Edição ou redação aplicável pendente de conferência.

<a id="ti23-17"></a>
### TI23-17 — 27005:2011 — identificação de riscos

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Investigar a relação entre ativos, ameaças, vulnerabilidades, controles e consequências no texto exigido.

**Verificação:** Após acesso licenciado, decompor um risco usando terminologia conferida na própria edição.

**Tipo:** procedimento. **Apoios recomendados:** TI23-16. **Relações:** nenhuma adicional registrada.

**Referências:** N01 — Catálogos históricos ISO correspondentes; localizar no texto ABNT licenciado da edição indicada antes de elaborar gabaritos.

**Condição da fonte:** Edição ou redação aplicável pendente de conferência.

<a id="ti23-18"></a>
### TI23-18 — 27005:2011 — análise e avaliação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Investigar como o texto diferencia análise de riscos e avaliação perante critérios definidos.

**Verificação:** Após acesso licenciado, explicar a distinção e localizar a fundamentação em um exemplo.

**Tipo:** comparação. **Apoios recomendados:** TI23-17. **Relações:** nenhuma adicional registrada.

**Referências:** N01 — Catálogos históricos ISO correspondentes; localizar no texto ABNT licenciado da edição indicada antes de elaborar gabaritos.

**Condição da fonte:** Edição ou redação aplicável pendente de conferência.

<a id="ti23-19"></a>
### TI23-19 — 27005:2011 — tratamento e aceitação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Investigar opções de tratamento, risco residual e responsabilidades de aceitação na edição exigida.

**Verificação:** Após acesso licenciado, justificar uma escolha de tratamento com referência ao texto correspondente.

**Tipo:** aplicação. **Apoios recomendados:** TI23-18. **Relações:** nenhuma adicional registrada.

**Referências:** N01 — Catálogos históricos ISO correspondentes; localizar no texto ABNT licenciado da edição indicada antes de elaborar gabaritos.

**Condição da fonte:** Edição ou redação aplicável pendente de conferência.

<a id="ti23-20"></a>
### TI23-20 — 27005:2011 — comunicação e consulta

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Investigar como participantes e informações circulam durante o processo de gestão de riscos.

**Verificação:** Após acesso licenciado, relacionar uma decisão de risco às partes que precisam participar ou ser informadas.

**Tipo:** procedimento. **Apoios recomendados:** TI23-16. **Relações:** nenhuma adicional registrada.

**Referências:** N01 — Catálogos históricos ISO correspondentes; localizar no texto ABNT licenciado da edição indicada antes de elaborar gabaritos.

**Condição da fonte:** Edição ou redação aplicável pendente de conferência.

<a id="ti23-21"></a>
### TI23-21 — 27005:2011 — monitoramento e revisão

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Investigar quando reavaliar riscos e revisar o processo segundo a edição exigida.

**Verificação:** Após acesso licenciado, identificar uma mudança que exige revisão e a passagem que orienta essa ação.

**Tipo:** aplicação. **Apoios recomendados:** TI23-19, TI23-20. **Relações:** nenhuma adicional registrada.

**Referências:** N01 — Catálogos históricos ISO correspondentes; localizar no texto ABNT licenciado da edição indicada antes de elaborar gabaritos.

**Condição da fonte:** Edição ou redação aplicável pendente de conferência.


<a id="ti24"></a>
## TI24 — Vírus, worm, cavalo de Troia, spyware, adware, keylogger, backdoor e rootkit

Classificação e resposta defensiva a códigos maliciosos; categorias podem coexistir no mesmo programa, e exemplos não incluem execução de malware.

<a id="ti24-01"></a>
### TI24-01 — Critérios de classificação de malware

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir forma de propagação, comportamento e finalidade ao classificar um código malicioso.

**Verificação:** Explicar por que um programa pode pertencer a mais de uma categoria descrita no edital.

**Tipo:** conceito. **Apoios recomendados:** TI21. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — cap. 4, §§4.1–4.9: Códigos maliciosos (Malware).

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti24-02"></a>
### TI24-02 — Vírus

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Reconhecer dependência de hospedeiro e propagação associada à execução ou circulação de conteúdo infectado.

**Verificação:** Distinguir um vírus de um programa autônomo num cenário de propagação fornecido.

**Tipo:** conceito. **Apoios recomendados:** TI24-01. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — cap. 4, §§4.1–4.9: Códigos maliciosos (Malware).

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti24-03"></a>
### TI24-03 — Worm

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar propagação autônoma e exploração de conectividade com disseminação de worms.

**Verificação:** Comparar a propagação de um worm com a de um vírus sem supor que todo worm tenha a mesma carga.

**Tipo:** comparação. **Apoios recomendados:** TI24-01, TI24-02. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — cap. 4, §§4.1–4.9: Códigos maliciosos (Malware).

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti24-04"></a>
### TI24-04 — Cavalo de Troia

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Reconhecer a apresentação de funcionalidade aparentemente legítima que oculta comportamento malicioso.

**Verificação:** Classificar um cenário de instalação enganosa e justificar por que o disfarce é relevante.

**Tipo:** conceito. **Apoios recomendados:** TI24-01. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — cap. 4, §§4.1–4.9: Códigos maliciosos (Malware).

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti24-05"></a>
### TI24-05 — Spyware

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Identificar coleta ou monitoramento indevido de informação e diferenciar categoria de mecanismo específico.

**Verificação:** Explicar que informação é coletada num cenário e como isso afeta a confidencialidade.

**Tipo:** aplicação. **Apoios recomendados:** TI24-01. **Relações:** TI21-02.

**Referências:** T13 — cap. 4, §§4.1–4.9: Códigos maliciosos (Malware).

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti24-06"></a>
### TI24-06 — Adware

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir exibição de publicidade de comportamentos invasivos de rastreamento ou instalação associados.

**Verificação:** Analisar um caso contextualizado sem classificar automaticamente qualquer publicidade como malware.

**Tipo:** comparação. **Apoios recomendados:** TI24-05. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — cap. 4, §§4.1–4.9: Códigos maliciosos (Malware).

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti24-07"></a>
### TI24-07 — Keylogger

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar captura de teclas com exposição de credenciais e limites de proteção por senha.

**Verificação:** Explicar por que a senha pode vazar antes de a comunicação ser cifrada.

**Tipo:** aplicação. **Apoios recomendados:** TI24-05. **Relações:** TI25, TI27.

**Referências:** T13 — cap. 4, §§4.1–4.9: Códigos maliciosos (Malware).

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti24-08"></a>
### TI24-08 — Backdoor

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Reconhecer mecanismos de acesso que contornam o caminho esperado de controle e autenticação.

**Verificação:** Identificar o desvio de acesso num cenário e distingui-lo do método inicial de infecção.

**Tipo:** conceito. **Apoios recomendados:** TI24-01. **Relações:** TI26.

**Referências:** T13 — cap. 4, §§4.1–4.9: Códigos maliciosos (Malware).

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti24-09"></a>
### TI24-09 — Rootkit

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar ocultação de componentes ou atividade com dificuldades de detecção e confiança no sistema.

**Verificação:** Explicar por que inspecionar somente processos visíveis pode ser insuficiente num sistema comprometido.

**Tipo:** conceito. **Apoios recomendados:** TI24-01. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — cap. 4, §§4.1–4.9: Códigos maliciosos (Malware).

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti24-10"></a>
### TI24-10 — Entrada, persistência e propagação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir como a ameaça chega, permanece e alcança outros ambientes sem confundir essas etapas.

**Verificação:** Decompor um cenário de incidente em entrada, persistência e propagação identificando evidências.

**Tipo:** procedimento. **Apoios recomendados:** TI24-02, TI24-03, TI24-04, TI24-08. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — cap. 4, §§4.1–4.9: Códigos maliciosos (Malware).

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti24-11"></a>
### TI24-11 — Sinais, detecção e falsos diagnósticos

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Separar indício de infecção de confirmação e relacionar evidências com mecanismos defensivos.

**Verificação:** Avaliar sinais de um caso fictício e indicar quais informações faltam para confirmar a hipótese.

**Tipo:** aplicação. **Apoios recomendados:** TI24-10. **Relações:** TI28.

**Referências:** T13 — cap. 4, §§4.1–4.9: Códigos maliciosos (Malware).

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti24-12"></a>
### TI24-12 — Prevenção, contenção e recuperação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar atualização, redução de privilégios, isolamento e restauração às etapas defensivas pertinentes.

**Verificação:** Escolher medidas para um incidente fictício e justificar por que remover um sintoma não prova recuperação.

**Tipo:** aplicação. **Apoios recomendados:** TI24-11. **Relações:** TI22, TI26.

**Referências:** T13 — cap. 4, §§4.1–4.9: Códigos maliciosos (Malware).

**Condição da fonte:** Referência do tema; cobertura específica a conferir.


<a id="ti25"></a>
## TI25 — Criptografia assimétrica/simétrica, certificados, assinaturas e hashes

Fundamentos criptográficos para interpretação de questões; a cartilha é de 2012 e algoritmos antigos citados nela, como RC4, 3DES, MD5 e SHA-1, não constituem recomendação atual. Sem projeto de criptografia própria.

<a id="ti25-01"></a>
### TI25-01 — Objetivos e limites da criptografia

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir proteção de conteúdo, integridade e autenticação sem atribuir todas as propriedades a qualquer cifra.

**Verificação:** Explicar qual objetivo uma solução de cifragem simples atende e que garantias ainda faltam.

**Tipo:** conceito. **Apoios recomendados:** TI21. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — cap. 9, §§9.1–9.4: Criptografia; complementar limites técnicos antes de criar questões factuais.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti25-02"></a>
### TI25-02 — Texto claro, cifra, algoritmo e chave

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Identificar entradas e saídas da cifragem e separar conhecimento do algoritmo de posse da chave.

**Verificação:** Rotular os componentes de um fluxo de cifragem e decifragem fornecido.

**Tipo:** conceito. **Apoios recomendados:** TI25-01. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — cap. 9, §§9.1–9.4: Criptografia; complementar limites técnicos antes de criar questões factuais.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti25-03"></a>
### TI25-03 — Criptografia simétrica

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar segredo compartilhado com cifragem e decifragem entre participantes autorizados.

**Verificação:** Desenhar quem precisa conhecer a chave numa comunicação simétrica e apontar a dificuldade de distribuição.

**Tipo:** conceito. **Apoios recomendados:** TI25-02. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — cap. 9, §§9.1–9.4: Criptografia; complementar limites técnicos antes de criar questões factuais.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti25-04"></a>
### TI25-04 — Criptografia assimétrica

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir os papéis de chave pública e privada conforme a operação e o objetivo pretendido.

**Verificação:** Explicar quem guarda cada chave num exemplo de cifragem destinada a um receptor.

**Tipo:** conceito. **Apoios recomendados:** TI25-02. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — cap. 9, §§9.1–9.4: Criptografia; complementar limites técnicos antes de criar questões factuais.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti25-05"></a>
### TI25-05 — Comparação e uso híbrido

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar vantagens e limitações dos dois modelos e a combinação de negociação com proteção de dados.

**Verificação:** Descrever um fluxo híbrido conceitual sem afirmar que toda versão de TLS usa o mesmo mecanismo.

**Tipo:** comparação. **Apoios recomendados:** TI25-03, TI25-04. **Relações:** TI29.

**Referências:** T13 — cap. 9, §§9.1–9.4: Criptografia; complementar limites técnicos antes de criar questões factuais.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti25-06"></a>
### TI25-06 — Ciclo de vida e comprometimento de chaves

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar geração, distribuição, armazenamento, troca e comprometimento de chaves com a segurança do sistema.

**Verificação:** Explicar o efeito de uma chave exposta e quais dados ou relações de confiança precisam ser reavaliados.

**Tipo:** aplicação. **Apoios recomendados:** TI25-03, TI25-04. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — cap. 9, §§9.1–9.4: Criptografia; complementar limites técnicos antes de criar questões factuais.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti25-07"></a>
### TI25-07 — Funções hash criptográficas

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir resumo de mensagem, cifragem reversível e codificação de representação.

**Verificação:** Classificar hash, cifragem e codificação em três exemplos justificando reversibilidade e finalidade.

**Tipo:** comparação. **Apoios recomendados:** TI25-02. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — cap. 9, §§9.1–9.4: Criptografia; complementar limites técnicos antes de criar questões factuais.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti25-08"></a>
### TI25-08 — Pré-imagem, segunda pré-imagem e colisão

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir as três propriedades de resistência de hashes sem supor ausência matemática de colisões.

**Verificação:** Explicar o que um atacante recebe e tenta encontrar em cada problema conceitual.

**Tipo:** comparação. **Apoios recomendados:** TI25-07. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — cap. 9, §§9.1–9.4: Criptografia; complementar limites técnicos antes de criar questões factuais.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti25-09"></a>
### TI25-09 — Hash, integridade e autenticidade

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Compreender por que um hash enviado junto de dados por um canal sem confiança não autentica o remetente.

**Verificação:** Analisar a troca simultânea de arquivo e hash por um adversário e identificar a garantia ausente.

**Tipo:** aplicação. **Apoios recomendados:** TI25-07, TI21-06. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — cap. 9, §§9.1–9.4: Criptografia; complementar limites técnicos antes de criar questões factuais.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti25-10"></a>
### TI25-10 — Assinatura digital

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar assinatura com chave privada e verificação com chave pública sem confundi-la com cifragem sigilosa.

**Verificação:** Desenhar geração e verificação de uma assinatura e explicar quais alterações invalidam a verificação.

**Tipo:** procedimento. **Apoios recomendados:** TI25-04, TI25-07. **Relações:** TI21-05.

**Referências:** T13 — cap. 9, §§9.1–9.4: Criptografia; complementar limites técnicos antes de criar questões factuais.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti25-11"></a>
### TI25-11 — Assinatura, identidade e limites do não repúdio

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir verificação matemática da assinatura de confiança na identidade e proteção da chave privada.

**Verificação:** Explicar por que verificar uma assinatura exige examinar também a associação da chave e seu comprometimento.

**Tipo:** comparação. **Apoios recomendados:** TI25-06, TI25-10. **Relações:** TI21-05.

**Referências:** T13 — cap. 9, §§9.1–9.4: Criptografia; complementar limites técnicos antes de criar questões factuais.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti25-12"></a>
### TI25-12 — Certificado digital e autoridade certificadora

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar identidade, chave pública e assinatura da autoridade no certificado.

**Verificação:** Identificar os papéis de titular, autoridade e verificador em uma cadeia simples.

**Tipo:** conceito. **Apoios recomendados:** TI25-10. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — cap. 9, §§9.1–9.4: Criptografia; complementar limites técnicos antes de criar questões factuais.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti25-13"></a>
### TI25-13 — Validação de certificados

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar cadeia de confiança, identidade esperada, validade e revogação à aceitação de um certificado.

**Verificação:** Analisar um certificado fictício e indicar uma falha que assinatura válida por si só não resolve.

**Tipo:** procedimento. **Apoios recomendados:** TI25-12. **Relações:** TI29.

**Referências:** T13 — cap. 9, §§9.1–9.4: Criptografia; complementar limites técnicos antes de criar questões factuais.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti25-14"></a>
### TI25-14 — Algoritmos históricos e revisão de segurança

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir descrição histórica do material de recomendação atual e reconhecer que garantias dependem de algoritmo e uso.

**Verificação:** Sinalizar exemplos antigos que exigem fonte atual complementar e evitar usá-los como escolha segura por padrão.

**Tipo:** comparação. **Apoios recomendados:** TI25-03, TI25-04, TI25-08. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — cap. 9, §§9.1–9.4: Criptografia; complementar limites técnicos antes de criar questões factuais.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.


<a id="ti26"></a>
## TI26 — Controle de acesso: autenticação, autorização, auditoria e RBAC

Modelo conceitual de acesso e auditoria; RBAC exige aprofundamento formal além dos exemplos OWASP. Relações de implementação em bancos ficam em TI20.

<a id="ti26-01"></a>
### TI26-01 — Identificação e autenticação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir a declaração de uma identidade da verificação de uma evidência vinculada a ela.

**Verificação:** Explicar por que informar um nome de usuário não comprova ser seu titular.

**Tipo:** comparação. **Apoios recomendados:** TI21-06. **Relações:** nenhuma adicional registrada.

**Referências:** T17 — Authentication, Authorization e Logging Cheat Sheets; subseção correspondente a conferir; T13 — §7.6, contas e senhas; introdução.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti26-02"></a>
### TI26-02 — Autenticação e autorização

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Separar validação de identidade da decisão sobre uma ação em um recurso.

**Verificação:** Analisar um usuário autenticado sem permissão e identificar a etapa que deve negar acesso.

**Tipo:** comparação. **Apoios recomendados:** TI26-01. **Relações:** nenhuma adicional registrada.

**Referências:** T17 — Authentication, Authorization e Logging Cheat Sheets; subseção correspondente a conferir; T13 — §7.6, contas e senhas; introdução.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti26-03"></a>
### TI26-03 — Sujeito, objeto, ação e decisão

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Representar uma solicitação de acesso com os elementos necessários à avaliação de permissão.

**Verificação:** Decompor três solicitações em identidade, recurso, operação e resultado esperado.

**Tipo:** procedimento. **Apoios recomendados:** TI26-02. **Relações:** nenhuma adicional registrada.

**Referências:** T17 — Authentication, Authorization e Logging Cheat Sheets; subseção correspondente a conferir; T13 — §7.6, contas e senhas; introdução.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti26-04"></a>
### TI26-04 — Negação por padrão e verificação de acesso

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar ausência de permissão explícita com decisão segura e necessidade de verificar cada operação.

**Verificação:** Identificar um caminho de acesso sem verificação num fluxo fictício e propor o ponto de controle.

**Tipo:** aplicação. **Apoios recomendados:** TI26-03. **Relações:** TI09.

**Referências:** T17 — Authentication, Authorization e Logging Cheat Sheets; subseção correspondente a conferir; T13 — §7.6, contas e senhas; introdução.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti26-05"></a>
### TI26-05 — Menor privilégio

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Limitar permissões ao necessário para uma função considerando escopo e duração.

**Verificação:** Revisar um conjunto de permissões fictício e justificar quais podem ser retiradas.

**Tipo:** aplicação. **Apoios recomendados:** TI26-03. **Relações:** nenhuma adicional registrada.

**Referências:** T17 — Authentication, Authorization e Logging Cheat Sheets; subseção correspondente a conferir; T13 — §7.6, contas e senhas; introdução.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti26-06"></a>
### TI26-06 — RBAC: usuários, papéis e permissões

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar atribuição de usuários a papéis e atribuição de permissões a papéis.

**Verificação:** Montar uma matriz simples de RBAC e determinar permissões efetivas sem atribuições diretas ocultas.

**Tipo:** procedimento. **Apoios recomendados:** TI26-03. **Relações:** nenhuma adicional registrada.

**Referências:** T17 — Authentication, Authorization e Logging Cheat Sheets; subseção correspondente a conferir; T13 — §7.6, contas e senhas; introdução.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti26-07"></a>
### TI26-07 — RBAC: hierarquia e ativação de papéis

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Investigar herança de permissões e escolha de papéis ativos em modelos formais de RBAC.

**Verificação:** Resolver uma hierarquia fornecida e distinguir papéis atribuídos de papéis ativados.

**Tipo:** procedimento. **Apoios recomendados:** TI26-06. **Relações:** nenhuma adicional registrada.

**Referências:** T17 — Authorization Cheat Sheet como entrada conceitual; fonte formal de hierarquias e restrições de RBAC ainda a selecionar.

**Condição da fonte:** Material específico pendente.

<a id="ti26-08"></a>
### TI26-08 — Separação de funções e restrições

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir concentração de privilégios de permissões incompatíveis para reduzir conflitos de responsabilidade.

**Verificação:** Identificar um usuário que poderia aprovar a própria operação e propor uma restrição de papéis.

**Tipo:** aplicação. **Apoios recomendados:** TI26-05, TI26-06. **Relações:** nenhuma adicional registrada.

**Referências:** T17 — Authorization Cheat Sheet como entrada conceitual; fonte formal de hierarquias e restrições de RBAC ainda a selecionar.

**Condição da fonte:** Material específico pendente.

<a id="ti26-09"></a>
### TI26-09 — RBAC e decisões por atributos

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Comparar decisões baseadas em papel com decisões que precisam do contexto ou atributos do recurso.

**Verificação:** Explicar um caso em que o papel sozinho não distingue o acesso autorizado ao registro.

**Tipo:** comparação. **Apoios recomendados:** TI26-06. **Relações:** nenhuma adicional registrada.

**Referências:** T17 — Authentication, Authorization e Logging Cheat Sheets; subseção correspondente a conferir; T13 — §7.6, contas e senhas; introdução.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti26-10"></a>
### TI26-10 — Ciclo de vida do acesso

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar concessão, mudança de função, revisão periódica e revogação de permissões.

**Verificação:** Acompanhar um usuário fictício que muda de função e apontar privilégios que não deveriam permanecer.

**Tipo:** procedimento. **Apoios recomendados:** TI26-05, TI26-06. **Relações:** nenhuma adicional registrada.

**Referências:** T17 — Authentication, Authorization e Logging Cheat Sheets; subseção correspondente a conferir; T13 — §7.6, contas e senhas; introdução.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti26-11"></a>
### TI26-11 — Auditoria e trilha de eventos

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Identificar quais dados permitem reconstruir quem tentou ou realizou uma ação sem registrar segredos desnecessários.

**Verificação:** Definir campos de um evento de acesso e justificar a exclusão de senha ou token do log.

**Tipo:** procedimento. **Apoios recomendados:** TI26-03. **Relações:** TI21-02.

**Referências:** T17 — Authentication, Authorization e Logging Cheat Sheets; subseção correspondente a conferir; T13 — §7.6, contas e senhas; introdução.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti26-12"></a>
### TI26-12 — Proteção e interpretação de registros

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar integridade, acesso restrito, correlação temporal e análise de logs com confiabilidade da auditoria.

**Verificação:** Reconstituir um incidente a partir de eventos fictícios e declarar o que os registros não comprovam.

**Tipo:** aplicação. **Apoios recomendados:** TI26-11. **Relações:** TI28.

**Referências:** T17 — Authentication, Authorization e Logging Cheat Sheets; subseção correspondente a conferir; T13 — §7.6, contas e senhas; introdução.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.


<a id="ti27"></a>
## TI27 — Autenticação forte com múltiplos fatores e single sign-on

MFA e SSO em nível de conceitos, fluxos e limitações; SAML é exemplo de federação, não sinônimo de todo SSO e não é exigida configuração de um provedor real.

<a id="ti27-01"></a>
### TI27-01 — Fatores de autenticação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir conhecimento, posse e características inerentes como categorias de evidência.

**Verificação:** Classificar cinco mecanismos de autenticação pelo fator que representam.

**Tipo:** conceito. **Apoios recomendados:** TI26-01. **Relações:** nenhuma adicional registrada.

**Referências:** T17 — Multifactor Authentication e SAML Security Cheat Sheets; subtópico específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti27-02"></a>
### TI27-02 — Duas etapas e múltiplos fatores

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir duas verificações da mesma categoria de uma combinação de fatores distintos.

**Verificação:** Comparar senha mais pergunta secreta com senha mais dispositivo de posse.

**Tipo:** comparação. **Apoios recomendados:** TI27-01. **Relações:** nenhuma adicional registrada.

**Referências:** T17 — Multifactor Authentication e SAML Security Cheat Sheets; subtópico específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti27-03"></a>
### TI27-03 — Independência dos fatores

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Avaliar como o comprometimento de um componente pode afetar mais de uma evidência de autenticação.

**Verificação:** Analisar dois fatores guardados no mesmo local e explicar o risco compartilhado.

**Tipo:** aplicação. **Apoios recomendados:** TI27-02. **Relações:** nenhuma adicional registrada.

**Referências:** T17 — Multifactor Authentication e SAML Security Cheat Sheets; subtópico específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti27-04"></a>
### TI27-04 — Senhas de uso único e dispositivos de posse

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar códigos temporários ou de uso único com prova de posse e limites contra captura e reutilização.

**Verificação:** Explicar por que um código de uso único não garante resistência a toda forma de phishing.

**Tipo:** conceito. **Apoios recomendados:** TI27-01. **Relações:** nenhuma adicional registrada.

**Referências:** T17 — Multifactor Authentication e SAML Security Cheat Sheets; subtópico específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti27-05"></a>
### TI27-05 — Biometria e seus limites

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir característica biométrica, mecanismo de comparação e consequências de erro de aceitação ou rejeição.

**Verificação:** Comparar riscos de perda de senha e exposição biométrica sem tratar biometria como segredo trocável equivalente.

**Tipo:** comparação. **Apoios recomendados:** TI27-01. **Relações:** nenhuma adicional registrada.

**Referências:** T17 — Multifactor Authentication e SAML Security Cheat Sheets; subtópico específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti27-06"></a>
### TI27-06 — Cadastro, troca e recuperação de fator

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar segurança da autenticação com os fluxos que adicionam ou recuperam fatores.

**Verificação:** Identificar como um fluxo de recuperação fraco contorna a proteção dos fatores cadastrados.

**Tipo:** aplicação. **Apoios recomendados:** TI27-03. **Relações:** TI26-10.

**Referências:** T17 — Multifactor Authentication e SAML Security Cheat Sheets; subtópico específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti27-07"></a>
### TI27-07 — MFA, sessão e reautenticação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir comprovação inicial da identidade de proteção posterior da sessão e de ações sensíveis.

**Verificação:** Explicar por que roubo de sessão pode produzir acesso mesmo após login com MFA.

**Tipo:** comparação. **Apoios recomendados:** TI27-02, TI26-02. **Relações:** TI09.

**Referências:** T17 — Multifactor Authentication e SAML Security Cheat Sheets; subtópico específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti27-08"></a>
### TI27-08 — Finalidade e limites do SSO

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar autenticação central e acesso a aplicações sem equiparar SSO a compartilhamento indiscriminado de senha.

**Verificação:** Desenhar um fluxo simples e mostrar quais sistemas passam a depender do provedor central.

**Tipo:** conceito. **Apoios recomendados:** TI26-01. **Relações:** nenhuma adicional registrada.

**Referências:** T17 — Multifactor Authentication e SAML Security Cheat Sheets; subtópico específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti27-09"></a>
### TI27-09 — Provedor de identidade e serviço

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir quem autentica o usuário de quem recebe e utiliza uma afirmação de identidade.

**Verificação:** Nomear os participantes e mensagens principais de um cenário de federação fornecido.

**Tipo:** procedimento. **Apoios recomendados:** TI27-08. **Relações:** nenhuma adicional registrada.

**Referências:** T17 — Multifactor Authentication e SAML Security Cheat Sheets; subtópico específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti27-10"></a>
### TI27-10 — Afirmações, destinatário e validade

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar aceitação de uma afirmação com origem confiável, destinatário esperado e intervalo de validade.

**Verificação:** Identificar uma afirmação fora de contexto que não deveria ser aceita mesmo com assinatura íntegra.

**Tipo:** aplicação. **Apoios recomendados:** TI27-09, TI25-10. **Relações:** nenhuma adicional registrada.

**Referências:** T17 — Multifactor Authentication e SAML Security Cheat Sheets; subtópico específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti27-11"></a>
### TI27-11 — Repetição e correlação em SSO

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Compreender riscos de reutilização de afirmações e de respostas desvinculadas da solicitação legítima.

**Verificação:** Explicar conceitualmente uma validação que impede aceitar uma resposta antiga no fluxo errado.

**Tipo:** aplicação. **Apoios recomendados:** TI27-10. **Relações:** nenhuma adicional registrada.

**Referências:** T17 — Multifactor Authentication e SAML Security Cheat Sheets; subtópico específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti27-12"></a>
### TI27-12 — SSO, MFA e concentração de confiança

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Analisar a combinação dos mecanismos e os efeitos de falha ou comprometimento do provedor de identidade.

**Verificação:** Comparar benefício de centralizar controles com o impacto de indisponibilidade ou acesso indevido central.

**Tipo:** aplicação. **Apoios recomendados:** TI27-03, TI27-08. **Relações:** TI22.

**Referências:** T17 — Multifactor Authentication e SAML Security Cheat Sheets; subtópico específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.


<a id="ti28"></a>
## TI28 — DoS/DDoS, IDS e IPS

Estudo defensivo de indisponibilidade e detecção/prevenção de intrusão; NIST SP800-94 é de 2007, fonte conceitual histórica, sem atestar sua suficiência para operação atual.

<a id="ti28-01"></a>
### TI28-01 — Negação de serviço e disponibilidade

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar exaustão ou bloqueio de recursos à impossibilidade de prestar um serviço legítimo.

**Verificação:** Distinguir uma falha comum de um cenário com indícios de negação intencional de serviço.

**Tipo:** conceito. **Apoios recomendados:** TI21-04. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — §3.7: negação de serviço; T16 — SP800-94, §§2–3: conceitos, tecnologias e métodos de detecção.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti28-02"></a>
### TI28-02 — DoS e DDoS

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir origem concentrada de ataque distribuído sem usar volume como único critério.

**Verificação:** Classificar cenários com uma ou várias origens e justificar a dificuldade de filtragem.

**Tipo:** comparação. **Apoios recomendados:** TI28-01. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — §3.7: negação de serviço; T16 — SP800-94, §§2–3: conceitos, tecnologias e métodos de detecção.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti28-03"></a>
### TI28-03 — Recursos e camadas afetadas

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir saturação de enlace, esgotamento de estado e sobrecarga da aplicação.

**Verificação:** Relacionar sintomas de indisponibilidade ao recurso predominante em três cenários.

**Tipo:** comparação. **Apoios recomendados:** TI28-01. **Relações:** TI09.

**Referências:** T13 — §3.7: negação de serviço; T16 — SP800-94, §§2–3: conceitos, tecnologias e métodos de detecção.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti28-04"></a>
### TI28-04 — Reflexão e amplificação: reconhecimento defensivo

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Reconhecer conceitualmente uso de terceiros e desproporção entre estímulo e resposta em ataques distribuídos.

**Verificação:** Explicar por que o tráfego recebido pode vir de serviços intermediários sem descrever execução do ataque.

**Tipo:** conceito. **Apoios recomendados:** TI28-02. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — §3.7: negação de serviço; T16 — SP800-94, §§2–3: conceitos, tecnologias e métodos de detecção.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti28-05"></a>
### TI28-05 — Medidas de redução de impacto

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar filtragem, limitação, capacidade e coordenação com responsáveis de rede às limitações de cada defesa.

**Verificação:** Escolher medidas para um cenário fictício e explicar por que uma regra local pode não aliviar um enlace já saturado.

**Tipo:** aplicação. **Apoios recomendados:** TI28-03, TI28-04. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — §3.7: negação de serviço; T16 — SP800-94, §§2–3: conceitos, tecnologias e métodos de detecção.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti28-06"></a>
### TI28-06 — IDS e IPS

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir observação e alerta de atuação para impedir tráfego ou atividade suspeita.

**Verificação:** Comparar posições passiva e em linha e indicar consequências para bloqueio e disponibilidade.

**Tipo:** comparação. **Apoios recomendados:** TI21-04. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — §3.7: negação de serviço; T16 — SP800-94, §§2–3: conceitos, tecnologias e métodos de detecção.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti28-07"></a>
### TI28-07 — Detecção em rede e em host

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Comparar visibilidade de sensores de rede com agentes que observam eventos do sistema hospedeiro.

**Verificação:** Escolher fontes de observação para dois incidentes e apontar pontos cegos.

**Tipo:** comparação. **Apoios recomendados:** TI28-06. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — §3.7: negação de serviço; T16 — SP800-94, §§2–3: conceitos, tecnologias e métodos de detecção.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti28-08"></a>
### TI28-08 — Detecção por assinatura

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar padrões conhecidos de eventos a alertas e limitações perante variações ou ameaças não catalogadas.

**Verificação:** Explicar o motivo de uma assinatura detectar um padrão e não cobrir toda a categoria de ataque.

**Tipo:** conceito. **Apoios recomendados:** TI28-06. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — §3.7: negação de serviço; T16 — SP800-94, §§2–3: conceitos, tecnologias e métodos de detecção.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti28-09"></a>
### TI28-09 — Detecção por anomalia

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar desvio de um comportamento de referência à geração de suspeitas.

**Verificação:** Analisar um pico legítimo de uso e justificar por que anomalia não equivale a ataque confirmado.

**Tipo:** comparação. **Apoios recomendados:** TI28-06. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — §3.7: negação de serviço; T16 — SP800-94, §§2–3: conceitos, tecnologias e métodos de detecção.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti28-10"></a>
### TI28-10 — Análise de protocolo com estado

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir observação de conformidade de protocolo da simples busca de sequência de bytes.

**Verificação:** Explicar um comportamento inesperado à luz de um estado de comunicação fornecido.

**Tipo:** conceito. **Apoios recomendados:** TI28-06. **Relações:** TI09.

**Referências:** T13 — §3.7: negação de serviço; T16 — SP800-94, §§2–3: conceitos, tecnologias e métodos de detecção.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti28-11"></a>
### TI28-11 — Falsos positivos e falsos negativos

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar erro de classificação, sensibilidade de detecção e efeito operacional dos alertas.

**Verificação:** Classificar quatro resultados de detecção e explicar o custo de bloquear uma atividade legítima.

**Tipo:** procedimento. **Apoios recomendados:** TI28-08, TI28-09. **Relações:** nenhuma adicional registrada.

**Referências:** T13 — §3.7: negação de serviço; T16 — SP800-94, §§2–3: conceitos, tecnologias e métodos de detecção.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti28-12"></a>
### TI28-12 — Correlação, resposta e limitações de visibilidade

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar alertas com logs e contexto antes de responder, considerando tráfego cifrado e pontos sem sensor.

**Verificação:** Interpretar um conjunto pequeno de evidências e declarar o que o IDS não consegue observar.

**Tipo:** aplicação. **Apoios recomendados:** TI28-07, TI28-11. **Relações:** TI26-12, TI29.

**Referências:** T13 — §3.7: negação de serviço; T16 — SP800-94, §§2–3: conceitos, tecnologias e métodos de detecção.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.


<a id="ti29"></a>
## TI29 — Comunicação segura: SSL/TLS

TLS1.3 é o recorte diretamente apoiado pela RFC8446; comparação histórica com SSL e TLS anteriores continua material a aprofundar. Não transformar compatibilidade histórica em recomendação de uso.

<a id="ti29-01"></a>
### TI29-01 — SSL, TLS e versões

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir nomes históricos da família de protocolos e a necessidade de identificar a versão discutida.

**Verificação:** Classificar uma afirmação como específica de TLS1.3 ou dependente de confirmação sobre versão antiga.

**Tipo:** comparação. **Apoios recomendados:** TI25. **Relações:** nenhuma adicional registrada.

**Referências:** T18 — RFC8446 cobre TLS1.3; fonte histórica complementar para SSL e TLS anteriores ainda a selecionar.

**Condição da fonte:** Material específico pendente.

<a id="ti29-02"></a>
### TI29-02 — Posição e objetivo do canal protegido

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar TLS com protocolos de aplicação e as garantias pretendidas entre as extremidades da conexão.

**Verificação:** Desenhar um fluxo HTTP sobre TLS e identificar onde ficam os dados em claro e protegidos.

**Tipo:** conceito. **Apoios recomendados:** TI09, TI25-01. **Relações:** nenhuma adicional registrada.

**Referências:** T18 — RFC8446, §§1–2 como entrada; seções técnicas específicas a conferir; T13 — §10.1: conexão segura, contexto histórico.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti29-03"></a>
### TI29-03 — Handshake e proteção dos dados

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir estabelecimento de parâmetros e chaves da proteção dos registros que carregam dados.

**Verificação:** Separar etapas de um fluxo simplificado em negociação, autenticação e transmissão protegida.

**Tipo:** conceito. **Apoios recomendados:** TI29-02. **Relações:** nenhuma adicional registrada.

**Referências:** T18 — RFC8446, §§1–2 como entrada; seções técnicas específicas a conferir; T13 — §10.1: conexão segura, contexto histórico.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti29-04"></a>
### TI29-04 — ClientHello, ServerHello e negociação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Identificar o papel das mensagens iniciais de TLS1.3 na seleção de parâmetros compatíveis.

**Verificação:** Explicar uma negociação fictícia e apontar a consequência de não haver opção comum permitida.

**Tipo:** procedimento. **Apoios recomendados:** TI29-03. **Relações:** nenhuma adicional registrada.

**Referências:** T18 — RFC8446, §§1–2 como entrada; seções técnicas específicas a conferir; T13 — §10.1: conexão segura, contexto histórico.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti29-05"></a>
### TI29-05 — Autenticação do servidor

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar certificado apresentado e prova de posse da chave com confiança na identidade do servidor.

**Verificação:** Distinguir apresentar um certificado de completar a autenticação criptográfica no handshake.

**Tipo:** conceito. **Apoios recomendados:** TI25-10, TI25-12, TI29-03. **Relações:** nenhuma adicional registrada.

**Referências:** T18 — RFC8446, §§1–2 como entrada; seções técnicas específicas a conferir; T13 — §10.1: conexão segura, contexto histórico.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti29-06"></a>
### TI29-06 — Validação da identidade esperada

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir certificado válido sob uma autoridade aceita de certificado correspondente ao serviço pretendido.

**Verificação:** Explicar por que uma cadeia válida para outro nome não basta para autenticar o serviço acessado.

**Tipo:** aplicação. **Apoios recomendados:** TI25-13, TI29-05. **Relações:** nenhuma adicional registrada.

**Referências:** T18 — RFC8446, §§1–2 como entrada; seções técnicas específicas a conferir; T13 — §10.1: conexão segura, contexto histórico.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti29-07"></a>
### TI29-07 — Autenticação de cliente e aplicação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir certificado de cliente opcional de login realizado pela aplicação depois do canal estabelecido.

**Verificação:** Comparar dois fluxos e identificar onde ocorre a autenticação do usuário em cada um.

**Tipo:** comparação. **Apoios recomendados:** TI29-05, TI26-01. **Relações:** nenhuma adicional registrada.

**Referências:** T18 — RFC8446, §§1–2 como entrada; seções técnicas específicas a conferir; T13 — §10.1: conexão segura, contexto histórico.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti29-08"></a>
### TI29-08 — Chaves de sessão e proteção autenticada

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar material de chave do handshake com cifragem e verificação de integridade dos registros TLS1.3.

**Verificação:** Explicar por que certificado e chave de sessão desempenham funções diferentes no fluxo.

**Tipo:** conceito. **Apoios recomendados:** TI25-05, TI29-03. **Relações:** nenhuma adicional registrada.

**Referências:** T18 — RFC8446, §§1–2 como entrada; seções técnicas específicas a conferir; T13 — §10.1: conexão segura, contexto histórico.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti29-09"></a>
### TI29-09 — Confirmação do handshake e alteração de mensagens

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar verificação do handshake à detecção de modificação na negociação.

**Verificação:** Explicar conceitualmente por que aceitar parâmetros negociados sem verificação comprometeria o canal.

**Tipo:** conceito. **Apoios recomendados:** TI29-04, TI29-08. **Relações:** nenhuma adicional registrada.

**Referências:** T18 — RFC8446, §§1–2 como entrada; seções técnicas específicas a conferir; T13 — §10.1: conexão segura, contexto histórico.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti29-10"></a>
### TI29-10 — Retomada de sessão e dados antecipados

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Reconhecer retomada de TLS1.3 e o cuidado específico com repetição de dados antecipados.

**Verificação:** Distinguir uma operação passível de repetição de outra cujo efeito tornaria a repetição problemática.

**Tipo:** comparação. **Apoios recomendados:** TI29-03, TI29-08. **Relações:** nenhuma adicional registrada.

**Referências:** T18 — RFC8446, §§1–2 como entrada; seções técnicas específicas a conferir; T13 — §10.1: conexão segura, contexto histórico.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti29-11"></a>
### TI29-11 — Limites de proteção de TLS

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir proteção em trânsito de segurança de extremidades, autorização da aplicação e dados em repouso.

**Verificação:** Identificar uma exposição que permanece possível mesmo com canal TLS corretamente estabelecido.

**Tipo:** aplicação. **Apoios recomendados:** TI29-02, TI26-02. **Relações:** nenhuma adicional registrada.

**Referências:** T18 — RFC8446, §§1–2 como entrada; seções técnicas específicas a conferir; T13 — §10.1: conexão segura, contexto histórico.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti29-12"></a>
### TI29-12 — Erros de certificado, versão e configuração

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Interpretar falhas de estabelecimento de canal sem confundir contorno do erro com solução da causa.

**Verificação:** Analisar um erro fictício e justificar a verificação necessária antes de aceitar a conexão.

**Tipo:** aplicação. **Apoios recomendados:** TI29-01, TI29-06, TI29-11. **Relações:** nenhuma adicional registrada.

**Referências:** T18 — RFC8446, §§1–2 como entrada; seções técnicas específicas a conferir; T13 — §10.1: conexão segura, contexto histórico.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.
