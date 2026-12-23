# TI — bancos de dados — subitens canônicos

Índice e critérios · CSV · JSON

Objetivos de estudo e critérios propostos de verificação. Referência disponível não significa unidade didática pronta nem conhecimento já demonstrado.

| Tema canônico | Subitens |
| --- | ---: |
| TI13 — Projeto conceitual, lógico e físico; ER; mapeamento ER-relacional | 14 |
| TI14 — Modelo e álgebra relacional | 14 |
| TI15 — Normalização | 15 |
| TI16 — SQL: definição e manipulação de dados | 16 |
| TI17 — Arquitetura de SGBD: armazenamento e indexação | 12 |
| TI18 — Processamento e otimização de consultas | 12 |
| TI19 — Transações, controle de concorrência e recuperação de falhas | 18 |
| TI20 — SQL Server e PostgreSQL | 20 |

<a id="ti13"></a>
## TI13 — Projeto conceitual, lógico e físico; ER; mapeamento ER-relacional

O projeto conceitual expressa regras do domínio; SQL fica em TI16 e armazenamento/indexação em TI17.

<a id="ti13-01"></a>
### TI13-01 — Projeto conceitual, lógico e físico

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir objetivo e produto de cada nível de projeto.

**Verificação:** Classificar uma regra de domínio, um esquema de tabelas e uma decisão de índice.

**Tipo:** comparação. **Apoios recomendados:** nenhum específico registrado. **Relações:** TI17.

**Referências:** T10 — Cap. 6, Database Design Using the E-R Model; localizar o slide correspondente antes da leitura dirigida.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti13-02"></a>
### TI13-02 — Entidades, conjuntos e identificadores

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Representar objetos do domínio e a regra que distingue suas ocorrências.

**Verificação:** Escolher identificador e justificar por que um atributo apenas descritivo pode falhar.

**Tipo:** conceito. **Apoios recomendados:** nenhum específico registrado. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 6, Database Design Using the E-R Model; localizar o slide correspondente antes da leitura dirigida.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti13-03"></a>
### TI13-03 — Atributos simples, compostos e multivalorados

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Separar decomposição de valor e multiplicidade de valores.

**Verificação:** Classificar atributos de um exemplo e desenhá-los conforme a notação declarada.

**Tipo:** comparação. **Apoios recomendados:** TI13-02. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 6, Database Design Using the E-R Model; localizar o slide correspondente antes da leitura dirigida.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti13-04"></a>
### TI13-04 — Relacionamentos, papéis e grau

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Representar associações entre conjuntos de entidades.

**Verificação:** Modelar uma associação autorreferente com os papéis sem ambiguidade.

**Tipo:** procedimento. **Apoios recomendados:** TI13-02. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 6, Database Design Using the E-R Model; localizar o slide correspondente antes da leitura dirigida.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti13-05"></a>
### TI13-05 — Cardinalidade e participação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Separar quantidade máxima de vínculos e obrigatoriedade de participação.

**Verificação:** Traduzir uma regra de negócio em limites mínimos e máximos.

**Tipo:** procedimento. **Apoios recomendados:** TI13-04. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 6, Database Design Using the E-R Model; localizar o slide correspondente antes da leitura dirigida.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti13-06"></a>
### TI13-06 — Entidades fracas e identificação dependente

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar existência e identificação de entidade ao proprietário.

**Verificação:** Modelar uma entidade fraca e indicar sua chave parcial.

**Tipo:** conceito. **Apoios recomendados:** TI13-02, TI13-04. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 6, Database Design Using the E-R Model; localizar o slide correspondente antes da leitura dirigida.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti13-07"></a>
### TI13-07 — Relacionamentos ternários e restrições

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Reconhecer quando três participantes não são preservados por associações binárias.

**Verificação:** Dar um exemplo de informação perdida numa decomposição inadequada.

**Tipo:** aplicação. **Apoios recomendados:** TI13-04, TI13-05. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 6, Database Design Using the E-R Model; localizar o slide correspondente antes da leitura dirigida.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti13-08"></a>
### TI13-08 — Especialização e generalização

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Representar supertipo e subtipos com restrições de cobertura e exclusividade.

**Verificação:** Anotar um modelo com especialização total ou parcial e disjunta ou sobreposta.

**Tipo:** conceito. **Apoios recomendados:** TI13-02. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 6, Database Design Using the E-R Model; localizar o slide correspondente antes da leitura dirigida.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti13-09"></a>
### TI13-09 — Mapeamento de entidades e atributos

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Transformar entidades e atributos simples ou multivalorados em relações.

**Verificação:** Produzir relações com chaves que preservem a identificação do modelo.

**Tipo:** procedimento. **Apoios recomendados:** TI13-02, TI13-03. **Relações:** TI14.

**Referências:** T10 — Cap. 6, Database Design Using the E-R Model; localizar o slide correspondente antes da leitura dirigida.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti13-10"></a>
### TI13-10 — Mapeamento de relacionamentos 1:1 e 1:N

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Posicionar chaves estrangeiras de acordo com cardinalidade e participação.

**Verificação:** Mapear dois exemplos justificando a tabela que recebe a referência.

**Tipo:** procedimento. **Apoios recomendados:** TI13-05, TI13-09. **Relações:** TI14.

**Referências:** T10 — Cap. 6, Database Design Using the E-R Model; localizar o slide correspondente antes da leitura dirigida.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti13-11"></a>
### TI13-11 — Mapeamento de relacionamentos N:N e n-ários

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Criar relação associativa preservando atributos da associação.

**Verificação:** Definir a chave de uma associação sem perder a multiplicidade declarada.

**Tipo:** procedimento. **Apoios recomendados:** TI13-04, TI13-05, TI13-09. **Relações:** TI14.

**Referências:** T10 — Cap. 6, Database Design Using the E-R Model; localizar o slide correspondente antes da leitura dirigida.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti13-12"></a>
### TI13-12 — Mapeamento de entidades fracas e hierarquias

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Comparar alternativas relacionais para identificação dependente e subtipos.

**Verificação:** Mapear um caso fraco e uma hierarquia indicando a restrição preservada.

**Tipo:** procedimento. **Apoios recomendados:** TI13-06, TI13-08, TI13-09. **Relações:** TI14.

**Referências:** T10 — Cap. 6, Database Design Using the E-R Model; localizar o slide correspondente antes da leitura dirigida.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti13-13"></a>
### TI13-13 — Validação do modelo com instâncias

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Usar exemplos e contraexemplos para testar regras e restrições.

**Verificação:** Apresentar uma instância permitida e outra rejeitada pelo esquema proposto.

**Tipo:** aplicação. **Apoios recomendados:** TI13-05, TI13-09. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 6, Database Design Using the E-R Model; localizar o slide correspondente antes da leitura dirigida.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti13-14"></a>
### TI13-14 — Passagem ao projeto físico

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar padrões de acesso a decisões físicas sem alterar a semântica do domínio.

**Verificação:** Distinguir restrição lógica de escolha de armazenamento em um cenário.

**Tipo:** aplicação. **Apoios recomendados:** TI13-01, TI13-13. **Relações:** TI17, TI18.

**Referências:** T10 — Cap. 6, fases de projeto; caps. 12–14 para o detalhe físico.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.


<a id="ti14"></a>
## TI14 — Modelo e álgebra relacional

Álgebra relacional é o núcleo; SQL e seus detalhes de nulos e duplicatas são tratados em TI16. Não adicionar cálculo relacional só porque aparece no capítulo 27.

<a id="ti14-01"></a>
### TI14-01 — Relação, tupla, atributo e domínio

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar estrutura relacional e conjunto de valores admissíveis.

**Verificação:** Identificar cada conceito em uma relação pequena.

**Tipo:** conceito. **Apoios recomendados:** nenhum específico registrado. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 2, Structure of Relational Databases, Example of a Instructor Relation e Attributes.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti14-02"></a>
### TI14-02 — Esquema e instância

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Separar definição estável e conjunto de tuplas num momento.

**Verificação:** Explicar por que inserir uma linha muda a instância sem mudar o esquema.

**Tipo:** comparação. **Apoios recomendados:** TI14-01. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 2, Database Schema.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti14-03"></a>
### TI14-03 — Semântica de conjunto e ausência de ordem

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Reconhecer que ordem de tuplas não identifica relações diferentes.

**Verificação:** Comparar duas apresentações e decidir se representam a mesma relação.

**Tipo:** conceito. **Apoios recomendados:** TI14-01. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 2, Relations are Unordered e Project Operation.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti14-04"></a>
### TI14-04 — Superchave, chave candidata e chave primária

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar unicidade, minimalidade e escolha de chave.

**Verificação:** Classificar conjuntos de atributos a partir de restrições fornecidas.

**Tipo:** comparação. **Apoios recomendados:** TI14-01. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 2, Keys.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti14-05"></a>
### TI14-05 — Chave estrangeira e integridade referencial

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar valores referenciados e relação referenciada.

**Verificação:** Identificar uma inserção que viola uma referência em dados fornecidos.

**Tipo:** procedimento. **Apoios recomendados:** TI14-04. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 2, Keys.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti14-06"></a>
### TI14-06 — Seleção de tuplas

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Aplicar um predicado para filtrar tuplas mantendo atributos.

**Verificação:** Calcular o resultado de uma seleção com condições combinadas.

**Tipo:** procedimento. **Apoios recomendados:** TI14-01. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 2, Select Operation.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti14-07"></a>
### TI14-07 — Projeção de atributos

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Selecionar atributos e tratar duplicatas segundo a semântica de conjunto.

**Verificação:** Calcular uma projeção e explicar por que seu número de tuplas pode diminuir.

**Tipo:** procedimento. **Apoios recomendados:** TI14-01, TI14-03. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 2, Project Operation.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti14-08"></a>
### TI14-08 — Renomeação e desambiguação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Usar nomes de relações e atributos para compor operações.

**Verificação:** Renomear uma ocorrência de relação numa consulta que a utiliza duas vezes.

**Tipo:** procedimento. **Apoios recomendados:** TI14-01. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 2, Relational Algebra: rename; conferir o slide de exemplo.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti14-09"></a>
### TI14-09 — União, interseção e diferença

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Aplicar operações de conjunto respeitando compatibilidade entre operandos.

**Verificação:** Calcular resultados e rejeitar uma operação com esquemas incompatíveis.

**Tipo:** procedimento. **Apoios recomendados:** TI14-01, TI14-03. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 2, operações de conjuntos; localizar os slides de cada operador.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti14-10"></a>
### TI14-10 — Produto cartesiano

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Combinar cada tupla de uma relação com cada tupla da outra.

**Verificação:** Calcular o tamanho e os atributos do resultado antes de aplicar um filtro.

**Tipo:** procedimento. **Apoios recomendados:** TI14-01. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 2, Cartesian-Product Operation.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti14-11"></a>
### TI14-11 — Junção por condição e junção natural

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar combinação de tuplas e condição de correspondência.

**Verificação:** Calcular duas junções e explicar a diferença de atributos na saída.

**Tipo:** comparação. **Apoios recomendados:** TI14-06, TI14-10. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 2, operações de junção; conferir natural join e theta join.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti14-12"></a>
### TI14-12 — Divisão relacional

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Interpretar consultas que exigem associação com todos os valores de um conjunto.

**Verificação:** Resolver um exemplo de todos os requisitos usando relações pequenas.

**Tipo:** procedimento. **Apoios recomendados:** TI14-07, TI14-09, TI14-10. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 2 é referência geral; material específico de divisão relacional a localizar.

**Condição da fonte:** Material específico pendente.

<a id="ti14-13"></a>
### TI14-13 — Composição de expressões algébricas

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Traduzir uma consulta curta em sequência de operadores.

**Verificação:** Escrever e avaliar uma expressão com seleção, junção e projeção.

**Tipo:** aplicação. **Apoios recomendados:** TI14-06, TI14-07, TI14-11. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 2, Composition of Relational Operations.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti14-14"></a>
### TI14-14 — Equivalência de expressões e fronteira com SQL

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Separar equivalência na álgebra de efeitos de duplicatas ou nulos em SQL.

**Verificação:** Comparar duas expressões simples e declarar as condições da equivalência.

**Tipo:** comparação. **Apoios recomendados:** TI14-03, TI14-13. **Relações:** TI16, TI18.

**Referências:** T10 — Cap. 2, composição; cap. 16, regras de equivalência, leitura específica a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.


<a id="ti15"></a>
## TI15 — Normalização

Concentra dependências e decomposição até BCNF, com noção de 4NF quando motivada pelo capítulo; não assume que uma amostra prova uma regra de domínio.

<a id="ti15-01"></a>
### TI15-01 — Redundância e anomalias

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar repetição de fatos a problemas de inserção, atualização e exclusão.

**Verificação:** Mostrar as três anomalias num esquema pequeno.

**Tipo:** conceito. **Apoios recomendados:** nenhum específico registrado. **Relações:** TI14.

**Referências:** T10 — Cap. 7, Relational Database Design; conferir a seção indicada antes da prática.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti15-02"></a>
### TI15-02 — Dependência funcional como regra

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir uma regra do domínio e coincidência em uma amostra de tuplas.

**Verificação:** Dar um contraexemplo que viola uma dependência candidata.

**Tipo:** conceito. **Apoios recomendados:** nenhum específico registrado. **Relações:** TI14.

**Referências:** T10 — Cap. 7, Functional Dependencies e Use of Functional Dependencies.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti15-03"></a>
### TI15-03 — Determinantes e dependências triviais

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar lados de uma dependência e inclusão de atributos.

**Verificação:** Classificar dependências triviais e não triviais.

**Tipo:** procedimento. **Apoios recomendados:** TI15-02. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 7, Relational Database Design; conferir a seção indicada antes da prática.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti15-04"></a>
### TI15-04 — Fecho de atributos

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Aplicar dependências para descobrir atributos determinados por um conjunto.

**Verificação:** Calcular um fecho passo a passo sem acrescentar atributos sem justificativa.

**Tipo:** procedimento. **Apoios recomendados:** TI15-02. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 7, Relational Database Design; conferir a seção indicada antes da prática.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti15-05"></a>
### TI15-05 — Chaves candidatas por dependências

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar fecho completo e minimalidade na identificação de chaves.

**Verificação:** Encontrar chaves candidatas e demonstrar por que cada atributo é necessário.

**Tipo:** procedimento. **Apoios recomendados:** TI15-04. **Relações:** TI14.

**Referências:** T10 — Cap. 7, Relational Database Design; conferir a seção indicada antes da prática.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti15-06"></a>
### TI15-06 — Inferência e cobertura de dependências

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar dependências equivalentes e remoção de redundância.

**Verificação:** Justificar uma dependência inferida e identificar um componente redundante.

**Tipo:** procedimento. **Apoios recomendados:** TI15-03, TI15-04. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 7, Relational Database Design; conferir a seção indicada antes da prática.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti15-07"></a>
### TI15-07 — Primeira forma normal

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar domínio de atributos e ausência de grupos repetitivos.

**Verificação:** Reestruturar um exemplo com grupos repetidos declarando o significado dos valores.

**Tipo:** procedimento. **Apoios recomendados:** TI15-01. **Relações:** TI13.

**Referências:** T10 — Cap. 7, Relational Database Design; conferir a seção indicada antes da prática.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti15-08"></a>
### TI15-08 — Segunda forma normal

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar chave composta e dependência parcial de atributo não primo.

**Verificação:** Identificar uma violação e propor decomposição que remova a dependência parcial.

**Tipo:** procedimento. **Apoios recomendados:** TI15-02, TI15-05, TI15-07. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 7, Relational Database Design; conferir a seção indicada antes da prática.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti15-09"></a>
### TI15-09 — Terceira forma normal

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Aplicar o critério de determinante e atributo primo para classificar o esquema.

**Verificação:** Verificar cada dependência e justificar se o esquema satisfaz 3NF.

**Tipo:** procedimento. **Apoios recomendados:** TI15-05, TI15-08. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 7, Third Normal Form; a partir da p. 25 do PDF no mapa original.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti15-10"></a>
### TI15-10 — Forma normal de Boyce–Codd

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar dependências não triviais e determinantes que são superchaves.

**Verificação:** Distinguir um esquema em 3NF de outro em BCNF usando as dependências dadas.

**Tipo:** comparação. **Apoios recomendados:** TI15-05, TI15-09. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 7, Boyce–Codd Normal Form, pp. 20–21 do PDF no mapa original.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti15-11"></a>
### TI15-11 — Decomposição sem perda

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Verificar se a recomposição introduz ou elimina informação.

**Verificação:** Construir uma instância que exponha tuplas espúrias de decomposição inadequada.

**Tipo:** procedimento. **Apoios recomendados:** TI15-02. **Relações:** TI14.

**Referências:** T10 — Cap. 7, Relational Database Design; conferir a seção indicada antes da prática.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti15-12"></a>
### TI15-12 — Preservação de dependências

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Separar ausência de perda e capacidade de verificar restrições localmente.

**Verificação:** Indicar uma dependência que exige recompor relações para ser verificada.

**Tipo:** comparação. **Apoios recomendados:** TI15-06, TI15-11. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 7, Relational Database Design; conferir a seção indicada antes da prática.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti15-13"></a>
### TI15-13 — Dependências multivaloradas e quarta forma normal

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Reconhecer fatos independentes multivalorados e a redundância que produzem.

**Verificação:** Decompor um exemplo simples e explicar a independência entre os fatos.

**Tipo:** conceito. **Apoios recomendados:** TI15-02, TI15-11. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — Cap. 7, referência do tema; localizar os slides de multivalued dependencies e 4NF antes da leitura.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti15-14"></a>
### TI15-14 — Síntese de esquema em terceira forma normal

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Aplicar uma cobertura de dependências à construção de um esquema em 3NF e conferir as propriedades do resultado.

**Verificação:** Normalizar um esquema pequeno até 3NF, identificando chaves, preservação de dependências e justificativa de decomposição sem perda.

**Tipo:** procedimento. **Apoios recomendados:** TI15-05, TI15-06, TI15-09, TI15-11, TI15-12. **Relações:** TI13.

**Referências:** T10 — Cap. 7, Relational Database Design; localizar procedimento de decomposição em 3NF antes da prática.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti15-15"></a>
### TI15-15 — Decomposição de esquema em Boyce–Codd

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Decompor um esquema por violações de BCNF e avaliar separadamente ausência de perda e preservação das dependências.

**Verificação:** Executar uma decomposição até BCNF e justificar cada divisão, indicando eventual dependência que deixa de ser verificável localmente.

**Tipo:** procedimento. **Apoios recomendados:** TI15-10, TI15-11, TI15-12. **Relações:** TI15-14.

**Referências:** T10 — Cap. 7, Relational Database Design; localizar algoritmo de decomposição em BCNF antes da prática.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.


<a id="ti16"></a>
## TI16 — SQL: definição e manipulação de dados

SQL geral: estudar o significado das operações antes de particularidades de PostgreSQL e SQL Server, reservadas a TI20; consultas em dados fictícios e alterações somente em base descartável.

<a id="ti16-01"></a>
### TI16-01 — DDL, DML e objetos do esquema

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir definição de estruturas, consulta e modificação de linhas sem confundir comando com objeto.

**Verificação:** Classificar CREATE, ALTER, SELECT, INSERT, UPDATE e DELETE justificando o efeito de cada um.

**Tipo:** conceito. **Apoios recomendados:** TI14. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 3–4: Introduction to SQL e Intermediate SQL; localizar a operação correspondente.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti16-02"></a>
### TI16-02 — Tipos de dados e valores permitidos

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar tipos numéricos, textuais e temporais com domínio, precisão e valores armazenáveis.

**Verificação:** Escolher tipos para cinco atributos e explicar um erro de conversão ou perda de precisão.

**Tipo:** aplicação. **Apoios recomendados:** TI14. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 3–4: Introduction to SQL e Intermediate SQL; localizar a operação correspondente.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti16-03"></a>
### TI16-03 — CREATE TABLE e restrições

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Definir tabelas com chaves, unicidade, nulidade e condições de integridade coerentes com o modelo.

**Verificação:** Escrever um esquema pequeno e prever quais inserções violam PRIMARY KEY, FOREIGN KEY, UNIQUE ou CHECK.

**Tipo:** procedimento. **Apoios recomendados:** TI13, TI16-02. **Relações:** TI15.

**Referências:** T10 — caps. 3–4: Introduction to SQL e Intermediate SQL; localizar a operação correspondente.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti16-04"></a>
### TI16-04 — ALTER e DROP: evolução estrutural

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir alteração de coluna ou restrição da remoção de objeto e avaliar dependências do esquema.

**Verificação:** Explicar o efeito de três mudanças de estrutura sobre dados e objetos dependentes sem executá-las em base real.

**Tipo:** comparação. **Apoios recomendados:** TI16-03. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 3–4: Introduction to SQL e Intermediate SQL; localizar a operação correspondente.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti16-05"></a>
### TI16-05 — SELECT, projeção e duplicatas

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Interpretar a lista de seleção, aliases e diferença entre resultados com e sem DISTINCT.

**Verificação:** Determinar as linhas devolvidas por duas consultas sobre uma tabela com duplicatas.

**Tipo:** procedimento. **Apoios recomendados:** TI14. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 3–4: Introduction to SQL e Intermediate SQL; localizar a operação correspondente.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti16-06"></a>
### TI16-06 — WHERE e composição de predicados

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Construir filtros com comparações, AND, OR, NOT, intervalos e padrões de texto.

**Verificação:** Prever o resultado de filtros com precedência de operadores e justificar o uso de parênteses.

**Tipo:** procedimento. **Apoios recomendados:** TI16-05. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 3–4: Introduction to SQL e Intermediate SQL; localizar a operação correspondente.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti16-07"></a>
### TI16-07 — NULL e lógica de três valores

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir ausência de valor, comparação com NULL e predicados IS NULL ou IS NOT NULL.

**Verificação:** Avaliar expressões com TRUE, FALSE e UNKNOWN e explicar quais linhas sobrevivem ao WHERE.

**Tipo:** conceito. **Apoios recomendados:** TI16-06. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 3–4: Introduction to SQL e Intermediate SQL; localizar a operação correspondente.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti16-08"></a>
### TI16-08 — Ordenação e estabilidade do resultado

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Usar ORDER BY com critérios sucessivos e distinguir ordenação explícita da ordem não garantida.

**Verificação:** Propor uma ordenação com desempate e explicar por que duas execuções sem ORDER BY podem divergir.

**Tipo:** procedimento. **Apoios recomendados:** TI16-05. **Relações:** TI20.

**Referências:** T10 — caps. 3–4: Introduction to SQL e Intermediate SQL; localizar a operação correspondente.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti16-09"></a>
### TI16-09 — INNER JOIN e relações entre tabelas

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Combinar tabelas por condições de junção sem multiplicar linhas inadvertidamente.

**Verificação:** Resolver uma junção de duas tabelas pequenas e explicar a cardinalidade do resultado.

**Tipo:** procedimento. **Apoios recomendados:** TI13, TI16-05. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 3–4: Introduction to SQL e Intermediate SQL; localizar a operação correspondente.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti16-10"></a>
### TI16-10 — OUTER JOIN e ausência de correspondência

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir preservação de linhas em LEFT, RIGHT e FULL JOIN e efeitos do filtro posterior.

**Verificação:** Comparar predicados em ON e WHERE em um LEFT JOIN que contenha registros sem correspondência.

**Tipo:** comparação. **Apoios recomendados:** TI16-07, TI16-09. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 3–4: Introduction to SQL e Intermediate SQL; localizar a operação correspondente.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti16-11"></a>
### TI16-11 — Agregações, GROUP BY e HAVING

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Separar cálculo de agregados, formação de grupos e filtragem antes ou depois da agregação.

**Verificação:** Calcular COUNT, SUM e AVG sobre dados com NULL e justificar onde aplicar cada filtro.

**Tipo:** procedimento. **Apoios recomendados:** TI16-07. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 3–4: Introduction to SQL e Intermediate SQL; localizar a operação correspondente.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti16-12"></a>
### TI16-12 — Subconsultas e correlação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir subconsulta escalar, IN e EXISTS e compreender a referência à consulta externa.

**Verificação:** Reescrever um teste de existência e explicar um caso em que NOT IN e NULL alteram o resultado.

**Tipo:** procedimento. **Apoios recomendados:** TI16-07, TI16-09. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 3–4: Introduction to SQL e Intermediate SQL; localizar a operação correspondente.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti16-13"></a>
### TI16-13 — UNION, INTERSECT e EXCEPT

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Comparar operações de conjuntos e variantes ALL considerando compatibilidade entre colunas.

**Verificação:** Produzir manualmente os resultados de operações sobre dois conjuntos com duplicatas.

**Tipo:** comparação. **Apoios recomendados:** TI16-05, TI14. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 3–4: Introduction to SQL e Intermediate SQL; localizar a operação correspondente.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti16-14"></a>
### TI16-14 — INSERT e carregamento por consulta

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Inserir linhas explícitas ou oriundas de SELECT respeitando tipos, colunas e restrições.

**Verificação:** Escrever inserções em uma tabela fictícia e prever uma rejeição por integridade referencial.

**Tipo:** procedimento. **Apoios recomendados:** TI16-03, TI16-05. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 3–4: Introduction to SQL e Intermediate SQL; localizar a operação correspondente.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti16-15"></a>
### TI16-15 — UPDATE e DELETE com escopo controlado

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Modificar ou remover somente as linhas identificadas pelo predicado e antecipar consequências.

**Verificação:** Mostrar as linhas afetadas antes e depois de uma alteração e explicar o risco da ausência de WHERE.

**Tipo:** procedimento. **Apoios recomendados:** TI16-06, TI16-14. **Relações:** TI19.

**Referências:** T10 — caps. 3–4: Introduction to SQL e Intermediate SQL; localizar a operação correspondente.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti16-16"></a>
### TI16-16 — Views e abstração de consultas

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Explicar como uma view nomeia uma consulta e distinguir sua definição dos dados das tabelas-base.

**Verificação:** Criar uma view conceitual e indicar limites de atualização que dependem da definição e do motor.

**Tipo:** aplicação. **Apoios recomendados:** TI16-09, TI16-11. **Relações:** TI20.

**Referências:** T10 — caps. 3–4: Introduction to SQL e Intermediate SQL; localizar a operação correspondente.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.


<a id="ti17"></a>
## TI17 — Arquitetura de SGBD: armazenamento e indexação

Arquitetura de armazenamento e índices em nível de SGBD; não exige administração de hardware nem configurações de serviços em produção.

<a id="ti17-01"></a>
### TI17-01 — Camadas de armazenamento

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir memória volátil, armazenamento persistente e o papel de cada camada no SGBD.

**Verificação:** Explicar onde um dado pode estar antes e depois de uma falha de energia.

**Tipo:** conceito. **Apoios recomendados:** TI14. **Relações:** TI19.

**Referências:** T10 — caps. 12–14: Physical Storage Systems, Data Storage Structures e Indexing.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti17-02"></a>
### TI17-02 — Blocos, páginas e custo de acesso

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar organização em páginas com quantidade de acessos de entrada e saída.

**Verificação:** Estimar o número de páginas de um conjunto de registros sob hipóteses explícitas.

**Tipo:** procedimento. **Apoios recomendados:** TI17-01. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 12–14: Physical Storage Systems, Data Storage Structures e Indexing.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti17-03"></a>
### TI17-03 — Registros fixos e variáveis

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Comparar formas de guardar campos fixos, variáveis e valores ausentes em uma página.

**Verificação:** Desenhar a disposição de dois tipos de registro e explicar o custo de uma alteração de tamanho.

**Tipo:** comparação. **Apoios recomendados:** TI17-02. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 12–14: Physical Storage Systems, Data Storage Structures e Indexing.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti17-04"></a>
### TI17-04 — Organização de arquivos de dados

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir arquivos heap, ordenados e organizados por hash conforme o tipo de acesso.

**Verificação:** Escolher uma organização para busca por igualdade ou intervalo e justificar a troca envolvida.

**Tipo:** comparação. **Apoios recomendados:** TI17-03. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 12–14: Physical Storage Systems, Data Storage Structures e Indexing.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti17-05"></a>
### TI17-05 — Buffer de páginas

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Explicar como o gerenciador de buffer medeia leituras, páginas modificadas e persistência.

**Verificação:** Traçar a passagem de uma página entre armazenamento e memória sem confundir buffer com arquivo.

**Tipo:** conceito. **Apoios recomendados:** TI17-01, TI17-02. **Relações:** TI19.

**Referências:** T10 — caps. 12–14: Physical Storage Systems, Data Storage Structures e Indexing.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti17-06"></a>
### TI17-06 — Chave de busca e entrada de índice

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir chave de pesquisa de índice, chave primária lógica e ponteiro para registro.

**Verificação:** Identificar esses elementos em um índice desenhado sobre um atributo que não é chave primária.

**Tipo:** conceito. **Apoios recomendados:** TI14, TI17-03. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 12–14: Physical Storage Systems, Data Storage Structures e Indexing.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti17-07"></a>
### TI17-07 — Índices densos, esparsos e ordenação física

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Comparar quantidade de entradas e dependência da organização dos dados em índices ordenados.

**Verificação:** Explicar quando um índice esparso é viável e calcular entradas em um exemplo pequeno.

**Tipo:** comparação. **Apoios recomendados:** TI17-04, TI17-06. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 12–14: Physical Storage Systems, Data Storage Structures e Indexing.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti17-08"></a>
### TI17-08 — Árvore B+ e busca por faixa

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar nós internos, folhas e encadeamento de folhas com buscas pontuais e por intervalo.

**Verificação:** Percorrer uma árvore B+ fornecida e indicar as páginas necessárias para uma faixa de valores.

**Tipo:** procedimento. **Apoios recomendados:** TI17-06. **Relações:** TI03.

**Referências:** T10 — caps. 12–14: Physical Storage Systems, Data Storage Structures e Indexing.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti17-09"></a>
### TI17-09 — Inserção e remoção em índice de árvore

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Compreender divisão, redistribuição e fusão de nós como manutenção das invariantes do índice.

**Verificação:** Traçar uma inserção que provoque divisão e explicar o efeito no custo de escrita.

**Tipo:** procedimento. **Apoios recomendados:** TI17-08. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 12–14: Physical Storage Systems, Data Storage Structures e Indexing.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti17-10"></a>
### TI17-10 — Indexação por hash

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar função hash, buckets e colisões à eficiência de consultas por igualdade.

**Verificação:** Comparar uma busca exata e uma busca por intervalo no mesmo índice hash.

**Tipo:** comparação. **Apoios recomendados:** TI17-06. **Relações:** TI02.

**Referências:** T10 — caps. 12–14: Physical Storage Systems, Data Storage Structures e Indexing.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti17-11"></a>
### TI17-11 — Índices compostos e cobertura

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Examinar como ordem das colunas e atributos presentes no índice afetam consultas específicas.

**Verificação:** Justificar qual consulta pode se beneficiar de um índice composto sob a implementação estudada.

**Tipo:** aplicação. **Apoios recomendados:** TI17-06, TI16. **Relações:** TI18, TI20.

**Referências:** T10 — caps. 12–14: Physical Storage Systems, Data Storage Structures e Indexing.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti17-12"></a>
### TI17-12 — Custos e escolha de índices

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Ponderar ganho de leitura, espaço consumido e manutenção em inserções, alterações e exclusões.

**Verificação:** Escolher um conjunto mínimo de índices para uma carga fictícia e explicitar os custos adicionais.

**Tipo:** aplicação. **Apoios recomendados:** TI17-09, TI17-10, TI17-11. **Relações:** TI18.

**Referências:** T10 — caps. 12–14: Physical Storage Systems, Data Storage Structures e Indexing.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.


<a id="ti18"></a>
## TI18 — Processamento e otimização de consultas

Distinguir equivalência lógica de custo físico; desempenho depende de dados, estatísticas e motor, sem promessa universal de consulta mais rápida.

<a id="ti18-01"></a>
### TI18-01 — Etapas de processamento de uma consulta

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar análise, tradução, otimização e execução com a transformação de SQL em resultado.

**Verificação:** Descrever a sequência de etapas e localizar onde se escolhem operadores físicos.

**Tipo:** conceito. **Apoios recomendados:** TI14, TI16. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 15–16: Query Processing e Query Optimization.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti18-02"></a>
### TI18-02 — Árvores de operadores lógicos

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Representar seleção, projeção e junção em uma árvore equivalente a uma consulta simples.

**Verificação:** Desenhar a árvore de uma consulta com filtro e duas tabelas identificando entradas e saída.

**Tipo:** procedimento. **Apoios recomendados:** TI14, TI16-09. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 15–16: Query Processing e Query Optimization.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti18-03"></a>
### TI18-03 — Equivalências e reescrita algébrica

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Aplicar equivalências válidas sem alterar a semântica da consulta ou ignorar duplicatas e NULL.

**Verificação:** Comparar duas reescritas e explicar as condições necessárias para preservar o resultado.

**Tipo:** procedimento. **Apoios recomendados:** TI18-02, TI16-07. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 15–16: Query Processing e Query Optimization.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti18-04"></a>
### TI18-04 — Antecipação de seleção e projeção

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Analisar quando reduzir linhas ou colunas intermediárias pode diminuir o trabalho de execução.

**Verificação:** Reescrever uma árvore e estimar quais resultados intermediários ficam menores.

**Tipo:** aplicação. **Apoios recomendados:** TI18-03. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 15–16: Query Processing e Query Optimization.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti18-05"></a>
### TI18-05 — Varredura completa e acesso por índice

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Comparar caminhos de acesso considerando seletividade, páginas e distribuição dos registros.

**Verificação:** Explicar um cenário em que varrer a tabela é preferível a usar um índice existente.

**Tipo:** comparação. **Apoios recomendados:** TI17, TI18-01. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 15–16: Query Processing e Query Optimization.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti18-06"></a>
### TI18-06 — Nested-loop join

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Compreender junção por laços aninhados e a influência de buffer e índice na relação interna.

**Verificação:** Traçar a execução sobre duas relações pequenas e estimar comparações ou leituras.

**Tipo:** procedimento. **Apoios recomendados:** TI16-09, TI17-02. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 15–16: Query Processing e Query Optimization.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti18-07"></a>
### TI18-07 — Sort-merge join

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar ordenação prévia e percurso coordenado com a execução de uma junção por igualdade.

**Verificação:** Simular a junção de listas ordenadas incluindo valores repetidos.

**Tipo:** procedimento. **Apoios recomendados:** TI16-09. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 15–16: Query Processing e Query Optimization.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti18-08"></a>
### TI18-08 — Hash join

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Explicar fases de construção e sondagem e o efeito da memória disponível.

**Verificação:** Distribuir entradas em buckets e identificar quais pares serão comparados.

**Tipo:** procedimento. **Apoios recomendados:** TI16-09, TI17-10. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 15–16: Query Processing e Query Optimization.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti18-09"></a>
### TI18-09 — Materialização e execução em pipeline

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir armazenamento de resultados intermediários de produção e consumo incremental.

**Verificação:** Identificar um operador bloqueante e explicar seu efeito numa árvore de execução.

**Tipo:** comparação. **Apoios recomendados:** TI18-01, TI18-02. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 15–16: Query Processing e Query Optimization.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti18-10"></a>
### TI18-10 — Estatísticas e estimativa de cardinalidade

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar cardinalidade, valores distintos e seletividade com estimativas usadas pelo otimizador.

**Verificação:** Calcular uma estimativa simples e apontar como correlação entre colunas pode invalidar a hipótese.

**Tipo:** procedimento. **Apoios recomendados:** TI18-05. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 15–16: Query Processing e Query Optimization.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti18-11"></a>
### TI18-11 — Ordem das junções e escolha por custo

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Comparar planos logicamente equivalentes usando tamanhos intermediários e custos estimados.

**Verificação:** Escolher entre duas ordens de junção com números fornecidos e explicar a decisão.

**Tipo:** aplicação. **Apoios recomendados:** TI18-06, TI18-07, TI18-08, TI18-10. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 15–16: Query Processing e Query Optimization.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti18-12"></a>
### TI18-12 — Leitura crítica de planos de execução

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir estimativa de custo, linhas estimadas e medidas observadas sem executar consultas destrutivas.

**Verificação:** Explicar um plano textual simples e identificar uma divergência entre estimativa e execução observada.

**Tipo:** aplicação. **Apoios recomendados:** TI18-11. **Relações:** TI20.

**Referências:** T10 — caps. 15–16: Query Processing e Query Optimization.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.


<a id="ti19"></a>
## TI19 — Transações, controle de concorrência e recuperação de falhas

Teoria comum a SGBDs: concorrência e recuperação são mecanismos diferentes e complementares; detalhes de PostgreSQL e SQL Server ficam em TI20.

<a id="ti19-01"></a>
### TI19-01 — Transação como unidade de trabalho

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Delimitar um conjunto de leituras e escritas que deve ser tratado como uma unidade.

**Verificação:** Identificar começo, confirmação e cancelamento em uma transferência fictícia.

**Tipo:** conceito. **Apoios recomendados:** TI14. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 17–19: Transactions, Concurrency Control e Recovery System.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti19-02"></a>
### TI19-02 — Atomicidade e consistência

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir execução integral de uma transação da preservação de invariantes da aplicação.

**Verificação:** Explicar por que uma transação atômica ainda pode conter uma regra de negócio incorreta.

**Tipo:** comparação. **Apoios recomendados:** TI19-01. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 17–19: Transactions, Concurrency Control e Recovery System.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti19-03"></a>
### TI19-03 — Isolamento e durabilidade

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Separar interferência entre transações de persistência dos efeitos após confirmação.

**Verificação:** Classificar falhas de isolamento e durabilidade em dois cenários independentes.

**Tipo:** comparação. **Apoios recomendados:** TI19-01. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 17–19: Transactions, Concurrency Control e Recovery System.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti19-04"></a>
### TI19-04 — Estados e término da transação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Reconhecer estados ativa, parcialmente confirmada, confirmada, falha e abortada.

**Verificação:** Traçar a mudança de estados quando ocorre uma falha antes ou depois da confirmação.

**Tipo:** procedimento. **Apoios recomendados:** TI19-01. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 17–19: Transactions, Concurrency Control e Recovery System.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti19-05"></a>
### TI19-05 — Escalonamentos seriais e concorrentes

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Representar intercalamentos de operações mantendo a ordem interna de cada transação.

**Verificação:** Construir dois escalonamentos para as mesmas operações e comparar seus resultados.

**Tipo:** procedimento. **Apoios recomendados:** TI19-01. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 17–19: Transactions, Concurrency Control e Recovery System.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti19-06"></a>
### TI19-06 — Conflitos entre operações

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Identificar conflitos leitura-escrita e escrita-escrita sobre o mesmo item de dados.

**Verificação:** Marcar os pares conflitantes em um escalonamento e justificar os pares independentes.

**Tipo:** procedimento. **Apoios recomendados:** TI19-05. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 17–19: Transactions, Concurrency Control e Recovery System.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti19-07"></a>
### TI19-07 — Serializabilidade por conflitos

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Usar o grafo de precedência para decidir equivalência a alguma ordem serial.

**Verificação:** Desenhar o grafo de um escalonamento e encontrar uma ordem serial ou demonstrar um ciclo.

**Tipo:** procedimento. **Apoios recomendados:** TI19-06. **Relações:** TI04.

**Referências:** T10 — caps. 17–19: Transactions, Concurrency Control e Recovery System.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti19-08"></a>
### TI19-08 — Escalonamentos recuperáveis e em cascata

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir dependência de leitura, confirmação prematura e necessidade de desfazer outras transações.

**Verificação:** Classificar escalonamentos quanto à recuperabilidade e apontar um cancelamento em cascata.

**Tipo:** comparação. **Apoios recomendados:** TI19-04, TI19-05. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 17–19: Transactions, Concurrency Control e Recovery System.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti19-09"></a>
### TI19-09 — Anomalias de concorrência

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir leitura suja, leitura não repetível, fantasma e atualização perdida.

**Verificação:** Reconstruir a sequência de operações responsável por cada anomalia em exemplos pequenos.

**Tipo:** comparação. **Apoios recomendados:** TI19-05. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 17–19: Transactions, Concurrency Control e Recovery System.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti19-10"></a>
### TI19-10 — Níveis de isolamento

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar os níveis de isolamento com anomalias e distinguir definição geral da implementação do motor.

**Verificação:** Comparar garantias em uma tabela de níveis explicitando o SGBD quando necessário.

**Tipo:** comparação. **Apoios recomendados:** TI19-09. **Relações:** TI20.

**Referências:** T10 — caps. 17–19: Transactions, Concurrency Control e Recovery System.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti19-11"></a>
### TI19-11 — Bloqueios compartilhados e exclusivos

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Aplicar compatibilidade entre modos de bloqueio e identificar quem deve aguardar.

**Verificação:** Completar uma matriz de compatibilidade e traçar uma disputa por dois dados.

**Tipo:** procedimento. **Apoios recomendados:** TI19-06. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 17–19: Transactions, Concurrency Control e Recovery System.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti19-12"></a>
### TI19-12 — Protocolo de bloqueio em duas fases

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar fases de aquisição e liberação de bloqueios à serializabilidade e às variantes do protocolo.

**Verificação:** Verificar se uma sequência respeita duas fases e explicar o que isso não garante sobre deadlock.

**Tipo:** procedimento. **Apoios recomendados:** TI19-07, TI19-11. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 17–19: Transactions, Concurrency Control e Recovery System.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti19-13"></a>
### TI19-13 — Deadlock e inanição

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir espera circular de adiamento indefinido e comparar prevenção, detecção e recuperação.

**Verificação:** Construir um grafo de espera e explicar a escolha de uma transação a cancelar.

**Tipo:** comparação. **Apoios recomendados:** TI19-11. **Relações:** TI04.

**Referências:** T10 — caps. 17–19: Transactions, Concurrency Control e Recovery System.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti19-14"></a>
### TI19-14 — Ordenação temporal e validação otimista

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Comparar controle por timestamps com leitura, validação e escrita de protocolos otimistas.

**Verificação:** Explicar por que um conflito pode provocar rejeição mesmo sem espera por bloqueio.

**Tipo:** comparação. **Apoios recomendados:** TI19-06. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 17–19: Transactions, Concurrency Control e Recovery System.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti19-15"></a>
### TI19-15 — Controle multiversão

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar versões de dados e visão de leitura ao isolamento sem equiparar MVCC a serialização automática.

**Verificação:** Traçar quais versões duas transações enxergam num cenário com atualização concorrente.

**Tipo:** conceito. **Apoios recomendados:** TI19-09. **Relações:** TI20.

**Referências:** T10 — caps. 17–19: Transactions, Concurrency Control e Recovery System.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti19-16"></a>
### TI19-16 — Classes de falha e registro de log

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir falha de transação, queda do sistema e perda de mídia identificando informações necessárias à recuperação.

**Verificação:** Classificar três falhas e indicar por que somente a memória de trabalho não basta.

**Tipo:** conceito. **Apoios recomendados:** TI17-01, TI19-04. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 17–19: Transactions, Concurrency Control e Recovery System.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti19-17"></a>
### TI19-17 — WAL, undo, redo e checkpoints

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar ordem de gravação do log, desfazimento, reaplicação e marcos de recuperação.

**Verificação:** Usar um log simplificado para indicar quais operações desfazer ou reaplicar após uma falha.

**Tipo:** procedimento. **Apoios recomendados:** TI19-16. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — caps. 17–19: Transactions, Concurrency Control e Recovery System.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti19-18"></a>
### TI19-18 — Backup e restauração consistente

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir recuperação por log de restauração de backup e considerar o ponto recuperável após perda de mídia.

**Verificação:** Ordenar backup e registros necessários a uma recuperação proposta e explicitar o que permanece perdido.

**Tipo:** aplicação. **Apoios recomendados:** TI19-17. **Relações:** TI22.

**Referências:** T10 — caps. 17–19: Transactions, Concurrency Control e Recovery System.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.


<a id="ti20"></a>
## TI20 — SQL Server e PostgreSQL

Dez recortes de PostgreSQL e dez de SQL Server, com objetivos paralelos para comparação; as versões de leitura são PostgreSQL 16 e SQL Server 2022, não versões fixadas pelo edital. Prática ainda não executada, sempre em dados fictícios e no motor correspondente.

<a id="ti20-01"></a>
### TI20-01 — PostgreSQL: bancos, esquemas e identificadores

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir banco, esquema e tabela e reconhecer resolução de nomes e identificadores delimitados.

**Verificação:** Interpretar nomes qualificados e explicar uma ambiguidade de esquema sem depender de outro SGBD.

**Tipo:** conceito. **Apoios recomendados:** TI13, TI16. **Relações:** TI20-11.

**Referências:** T11 — PostgreSQL 16, índice oficial: bancos, esquemas e identificadores; trecho específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti20-02"></a>
### TI20-02 — PostgreSQL: tipos e conversões

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Reconhecer tipos usuais do PostgreSQL e conversões explícitas em expressões SQL.

**Verificação:** Interpretar valores numéricos, booleanos, textuais e temporais indicando o tipo do resultado.

**Tipo:** procedimento. **Apoios recomendados:** TI16-02. **Relações:** TI20-12.

**Referências:** T11 — PostgreSQL 16, índice oficial: tipos e conversões; trecho específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti20-03"></a>
### TI20-03 — PostgreSQL: chaves geradas e restrições

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir colunas identity, sequências e restrições de integridade em tabelas PostgreSQL.

**Verificação:** Interpretar um CREATE TABLE e explicar a origem do identificador e as restrições aplicáveis.

**Tipo:** procedimento. **Apoios recomendados:** TI16-03. **Relações:** TI20-13.

**Referências:** T11 — PostgreSQL 16, índice oficial: chaves geradas e restrições; trecho específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti20-04"></a>
### TI20-04 — PostgreSQL: consultas, LIMIT e OFFSET

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Aplicar filtros e paginação com ordenação explícita e desempate no PostgreSQL.

**Verificação:** Prever quais linhas uma consulta paginada retorna e corrigir uma ordenação ambígua.

**Tipo:** procedimento. **Apoios recomendados:** TI16-06, TI16-08. **Relações:** TI20-14.

**Referências:** T11 — PostgreSQL 16, índice oficial: consultas, LIMIT e OFFSET; trecho específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti20-05"></a>
### TI20-05 — PostgreSQL: manipulação e RETURNING

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Reconhecer a manipulação de dados com recuperação de valores afetados por RETURNING.

**Verificação:** Escrever uma alteração fictícia que retorne a chave afetada e explicar o resultado esperado.

**Tipo:** procedimento. **Apoios recomendados:** TI16-14, TI16-15. **Relações:** TI20-15.

**Referências:** T11 — PostgreSQL 16, índice oficial: manipulação e RETURNING; trecho específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti20-06"></a>
### TI20-06 — PostgreSQL: agregação e funções de janela

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir agrupamento que reduz linhas de cálculo de janela que preserva linhas.

**Verificação:** Comparar SUM agrupado com SUM sobre uma partição em um conjunto pequeno.

**Tipo:** comparação. **Apoios recomendados:** TI16-11. **Relações:** TI20-16.

**Referências:** T11 — PostgreSQL 16, índice oficial: agregação e funções de janela; trecho específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti20-07"></a>
### TI20-07 — PostgreSQL: transações e MVCC

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar comandos de transação, níveis de isolamento e visibilidade de versões no PostgreSQL.

**Verificação:** Explicar o que duas sessões veem numa sequência fornecida indicando o nível de isolamento usado.

**Tipo:** aplicação. **Apoios recomendados:** TI19. **Relações:** TI20-17.

**Referências:** T11 — PostgreSQL 16, índice oficial: transações e MVCC; trecho específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti20-08"></a>
### TI20-08 — PostgreSQL: índices e EXPLAIN

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Ler um plano PostgreSQL e relacionar operadores de acesso aos índices disponíveis.

**Verificação:** Interpretar um plano fornecido e diferenciar EXPLAIN de uma opção que executa a consulta.

**Tipo:** procedimento. **Apoios recomendados:** TI17, TI18. **Relações:** TI20-18.

**Referências:** T11 — PostgreSQL 16, índice oficial: índices e EXPLAIN; trecho específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti20-09"></a>
### TI20-09 — PostgreSQL: roles e privilégios

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir role, associação a role e concessão de privilégio sobre objetos.

**Verificação:** Explicar quem pode consultar uma tabela em um exemplo de GRANT e associações.

**Tipo:** procedimento. **Apoios recomendados:** TI26. **Relações:** TI20-19.

**Referências:** T11 — PostgreSQL 16, índice oficial: roles e privilégios; trecho específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti20-10"></a>
### TI20-10 — PostgreSQL: backup, WAL e recuperação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir backup lógico, cópia física e função do WAL em recuperação PostgreSQL.

**Verificação:** Escolher uma abordagem conceitual de restauração e declarar quais artefatos são necessários.

**Tipo:** comparação. **Apoios recomendados:** TI19-18. **Relações:** TI20-20.

**Referências:** T11 — PostgreSQL 16, índice oficial: backup, WAL e recuperação; trecho específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti20-11"></a>
### TI20-11 — SQL Server: instância, bancos, esquemas e objetos

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir níveis de organização de objetos e interpretar nomes qualificados em SQL Server.

**Verificação:** Identificar banco, esquema e objeto em exemplos e comparar a organização com PostgreSQL.

**Tipo:** conceito. **Apoios recomendados:** TI13, TI16. **Relações:** TI20-01.

**Referências:** T12 — Referência Transact-SQL e documentação SQL Server 2022: instância, bancos, esquemas e objetos; trecho específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti20-12"></a>
### TI20-12 — SQL Server: tipos e conversões em T-SQL

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Reconhecer tipos usuais e uso de CAST ou CONVERT sem presumir equivalência de tipos entre motores.

**Verificação:** Interpretar uma conversão numérica ou temporal e apontar a informação que pode ser perdida.

**Tipo:** procedimento. **Apoios recomendados:** TI16-02. **Relações:** TI20-02.

**Referências:** T12 — Referência Transact-SQL e documentação SQL Server 2022: tipos e conversões em T-SQL; trecho específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti20-13"></a>
### TI20-13 — SQL Server: IDENTITY, SEQUENCE e restrições

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir geração de números por identidade ou sequência das garantias de unicidade e integridade.

**Verificação:** Explicar por que uma coluna gerada não dispensa examinar as restrições declaradas.

**Tipo:** comparação. **Apoios recomendados:** TI16-03. **Relações:** TI20-03.

**Referências:** T12 — Referência Transact-SQL e documentação SQL Server 2022: IDENTITY, SEQUENCE e restrições; trecho específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti20-14"></a>
### TI20-14 — SQL Server: TOP, ORDER BY e paginação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Interpretar limitação e paginação de resultados com sintaxe T-SQL e ordem definida.

**Verificação:** Reescrever uma consulta de primeiras linhas usando critério de ordenação com desempate.

**Tipo:** procedimento. **Apoios recomendados:** TI16-06, TI16-08. **Relações:** TI20-04.

**Referências:** T12 — Referência Transact-SQL e documentação SQL Server 2022: TOP, ORDER BY e paginação; trecho específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti20-15"></a>
### TI20-15 — SQL Server: DML e OUTPUT

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar INSERT, UPDATE ou DELETE com a recuperação das linhas afetadas por OUTPUT.

**Verificação:** Interpretar uma operação fictícia e distinguir valores anteriores e posteriores disponibilizados.

**Tipo:** procedimento. **Apoios recomendados:** TI16-14, TI16-15. **Relações:** TI20-05.

**Referências:** T12 — Referência Transact-SQL e documentação SQL Server 2022: DML e OUTPUT; trecho específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti20-16"></a>
### TI20-16 — SQL Server: agregação e funções de janela

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Interpretar OVER, PARTITION BY e ordenação em funções de janela T-SQL.

**Verificação:** Calcular um total por partição ou numeração de linhas sem confundir janela com GROUP BY.

**Tipo:** procedimento. **Apoios recomendados:** TI16-11. **Relações:** TI20-06.

**Referências:** T12 — Referência Transact-SQL e documentação SQL Server 2022: agregação e funções de janela; trecho específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti20-17"></a>
### TI20-17 — SQL Server: transações, bloqueios e versionamento

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar controle transacional e opções de isolamento aos mecanismos do SQL Server.

**Verificação:** Analisar duas sessões fornecidas sem presumir que a configuração de versionamento esteja habilitada.

**Tipo:** aplicação. **Apoios recomendados:** TI19. **Relações:** TI20-07.

**Referências:** T12 — Referência Transact-SQL e documentação SQL Server 2022: transações, bloqueios e versionamento; trecho específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti20-18"></a>
### TI20-18 — SQL Server: índices e planos de execução

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir índices clustered e nonclustered e reconhecer operadores em planos do SQL Server.

**Verificação:** Explicar uma escolha de acesso em plano fornecido sem transpor automaticamente termos do PostgreSQL.

**Tipo:** comparação. **Apoios recomendados:** TI17, TI18. **Relações:** TI20-08.

**Referências:** T12 — Referência Transact-SQL e documentação SQL Server 2022: índices e planos de execução; trecho específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti20-19"></a>
### TI20-19 — SQL Server: logins, usuários e roles

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir autenticação na instância, usuário no banco e permissões atribuídas a papéis.

**Verificação:** Traçar como uma identidade recebe acesso a um objeto e apontar uma permissão excessiva.

**Tipo:** procedimento. **Apoios recomendados:** TI26. **Relações:** TI20-09.

**Referências:** T12 — Referência Transact-SQL e documentação SQL Server 2022: logins, usuários e roles; trecho específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti20-20"></a>
### TI20-20 — SQL Server: backup e log de transações

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar backups de banco, diferenciais e de log às possibilidades de restauração e ao modelo de recuperação.

**Verificação:** Ordenar os artefatos fornecidos para uma restauração e justificar uma quebra na cadeia de log.

**Tipo:** aplicação. **Apoios recomendados:** TI19-18. **Relações:** TI20-10.

**Referências:** T12 — Referência Transact-SQL e documentação SQL Server 2022: backup e log de transações; trecho específico a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.
