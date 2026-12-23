# TI — Data Warehouse e BI — subitens canônicos

Índice e critérios · CSV · JSON

Objetivos de estudo e critérios propostos de verificação. Referência disponível não significa unidade didática pronta nem conhecimento já demonstrado.

| Tema canônico | Subitens |
| --- | ---: |
| TI30 — Data Warehouse e Business Intelligence | 14 |

<a id="ti30"></a>
## TI30 — Data Warehouse e Business Intelligence

Modelagem e uso analítico de dados ligados a Data Warehouse e BI; não exige ferramenta Power BI, nuvem, aprendizado de máquina ou engenharia de grandes plataformas.

<a id="ti30-01"></a>
### TI30-01 — BI e perguntas de negócio

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar coleta e análise de dados à produção de informação para decisões claramente definidas.

**Verificação:** Traduzir uma pergunta de gestão em indicador, dimensões de análise e período de referência.

**Tipo:** aplicação. **Apoios recomendados:** nenhum específico registrado. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — cap. 11: Data Warehousing e Online Analytical Processing; T19 — Esquema em estrela: fatos, dimensões e relacionamentos; subseção específica a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti30-02"></a>
### TI30-02 — OLTP e processamento analítico

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Comparar transações operacionais com consultas históricas agregadas quanto a objetivo e padrão de acesso.

**Verificação:** Classificar duas cargas de trabalho e justificar por que o mesmo esquema pode não servir igualmente às duas.

**Tipo:** comparação. **Apoios recomendados:** TI14. **Relações:** TI19.

**Referências:** T10 — cap. 11: Data Warehousing e Online Analytical Processing; T19 — Esquema em estrela: fatos, dimensões e relacionamentos; subseção específica a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti30-03"></a>
### TI30-03 — Finalidade do Data Warehouse

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar integração, histórico e consulta analítica com a organização de um repositório de apoio à decisão.

**Verificação:** Explicar por que copiar tabelas operacionais isoladas não resolve automaticamente uma necessidade analítica.

**Tipo:** conceito. **Apoios recomendados:** TI30-01, TI30-02. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — cap. 11: Data Warehousing e Online Analytical Processing; T19 — Esquema em estrela: fatos, dimensões e relacionamentos; subseção específica a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti30-04"></a>
### TI30-04 — Fontes, integração e qualidade de dados

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Identificar divergências de chaves, formatos, unidades e significado entre fontes que alimentarão a análise.

**Verificação:** Conciliar dois pequenos conjuntos de dados explicitando uma regra de padronização.

**Tipo:** procedimento. **Apoios recomendados:** TI30-03, TI13. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — cap. 11: Data Warehousing e Online Analytical Processing; T19 — Esquema em estrela: fatos, dimensões e relacionamentos; subseção específica a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti30-05"></a>
### TI30-05 — ETL e ELT

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir extração, transformação e carga e comparar a ordem de transformação nos dois fluxos.

**Verificação:** Desenhar os dois fluxos e indicar onde uma regra de limpeza seria executada em cada um.

**Tipo:** comparação. **Apoios recomendados:** TI30-04. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — cap. 11: Data Warehousing e Online Analytical Processing; T19 — Esquema em estrela: fatos, dimensões e relacionamentos; subseção específica a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti30-06"></a>
### TI30-06 — Área intermediária e rastreabilidade

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar preparação de dados e registro de origem com reprocessamento e explicação de divergências.

**Verificação:** Acompanhar um valor desde sua origem até um indicador e identificar que informação de proveniência falta.

**Tipo:** procedimento. **Apoios recomendados:** TI30-05. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — cap. 11: Data Warehousing e Online Analytical Processing; T19 — Esquema em estrela: fatos, dimensões e relacionamentos; subseção específica a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti30-07"></a>
### TI30-07 — Fatos, medidas e granularidade

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Definir o evento representado por uma linha de fato e distinguir chave dimensional de medida.

**Verificação:** Declarar o grão de uma tabela de vendas fictícia e identificar uma mistura indevida de níveis.

**Tipo:** procedimento. **Apoios recomendados:** TI30-03, TI13. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — cap. 11: Data Warehousing e Online Analytical Processing; T19 — Esquema em estrela: fatos, dimensões e relacionamentos; subseção específica a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti30-08"></a>
### TI30-08 — Dimensões e atributos descritivos

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar dimensões com perspectivas de análise e atributos usados para filtrar ou agrupar fatos.

**Verificação:** Propor dimensões de tempo, produto e local para um fato sem alterar a granularidade declarada.

**Tipo:** procedimento. **Apoios recomendados:** TI30-07. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — cap. 11: Data Warehousing e Online Analytical Processing; T19 — Esquema em estrela: fatos, dimensões e relacionamentos; subseção específica a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti30-09"></a>
### TI30-09 — Esquema estrela e floco de neve

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Comparar dimensões concentradas ou normalizadas e seus relacionamentos com a tabela de fatos.

**Verificação:** Desenhar os dois esquemas para o mesmo cenário e discutir simplicidade e redundância.

**Tipo:** comparação. **Apoios recomendados:** TI30-07, TI30-08, TI15. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — cap. 11: Data Warehousing e Online Analytical Processing; T19 — Esquema em estrela: fatos, dimensões e relacionamentos; subseção específica a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti30-10"></a>
### TI30-10 — Chaves e histórico das dimensões

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir chave operacional de identificador analítico e reconhecer necessidade de preservar alterações históricas.

**Verificação:** Explicar como uma mudança de atributo dimensional pode afetar a leitura de fatos antigos.

**Tipo:** conceito. **Apoios recomendados:** TI30-08. **Relações:** TI16.

**Referências:** T10 — cap. 11: Data Warehousing e Online Analytical Processing; T19 — Esquema em estrela: fatos, dimensões e relacionamentos; subseção específica a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti30-11"></a>
### TI30-11 — Medidas aditivas e agregação correta

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Verificar em quais dimensões uma medida pode ser somada sem gerar indicador enganoso.

**Verificação:** Comparar total de vendas, saldo e taxa identificando agregações válidas e inválidas.

**Tipo:** aplicação. **Apoios recomendados:** TI30-07, TI16-11. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — cap. 11: Data Warehousing e Online Analytical Processing; T19 — Esquema em estrela: fatos, dimensões e relacionamentos; subseção específica a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti30-12"></a>
### TI30-12 — Hierarquias e níveis de análise

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar níveis como dia, mês e ano com detalhamento e agregação de resultados.

**Verificação:** Organizar uma hierarquia e explicar o que se perde ao subir de nível.

**Tipo:** conceito. **Apoios recomendados:** TI30-08. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — cap. 11: Data Warehousing e Online Analytical Processing; T19 — Esquema em estrela: fatos, dimensões e relacionamentos; subseção específica a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti30-13"></a>
### TI30-13 — OLAP: seleção, detalhamento e rotação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir slice, dice, drill-down, roll-up e pivot como operações de exploração multidimensional.

**Verificação:** Identificar a operação correspondente a cada mudança solicitada numa análise fictícia.

**Tipo:** procedimento. **Apoios recomendados:** TI30-12, TI30-11. **Relações:** nenhuma adicional registrada.

**Referências:** T10 — cap. 11: Data Warehousing e Online Analytical Processing; T19 — Esquema em estrela: fatos, dimensões e relacionamentos; subseção específica a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti30-14"></a>
### TI30-14 — Indicadores, relatórios e leitura crítica

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Conferir definição, denominador, filtros e atualização antes de interpretar um resultado de BI.

**Verificação:** Explicar duas conclusões divergentes produzidas por períodos ou filtros diferentes do mesmo indicador.

**Tipo:** aplicação. **Apoios recomendados:** TI30-01, TI30-11, TI30-13. **Relações:** MA11, MA13.

**Referências:** T10 — cap. 11: Data Warehousing e Online Analytical Processing; T19 — Esquema em estrela: fatos, dimensões e relacionamentos; subseção específica a conferir.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.
