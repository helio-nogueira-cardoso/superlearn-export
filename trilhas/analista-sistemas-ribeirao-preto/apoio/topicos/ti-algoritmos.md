# TI — estruturas de dados e algoritmos — subitens canônicos

Índice e critérios · CSV · JSON

Objetivos de estudo e critérios propostos de verificação. Referência disponível não significa unidade didática pronta nem conhecimento já demonstrado.

| Tema canônico | Subitens |
| --- | ---: |
| TI01 — Listas lineares, pilhas e filas | 16 |
| TI02 — Matrizes esparsas | 10 |
| TI03 — Árvores de busca e balanceadas | 14 |
| TI04 — Grafos: conceitos, aplicações, representações e algoritmos | 16 |

<a id="ti01"></a>
## TI01 — Listas lineares, pilhas e filas

Distingue contrato, representação e operações; custos são analisados em função do tamanho, sem exigir implementação de uma biblioteca completa.

<a id="ti01-01"></a>
### TI01-01 — Sequência lógica e posição na lista

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir ordem lógica, índice e posição de armazenamento.

**Verificação:** Desenhar a ordem dos elementos de uma lista a partir de sua representação.

**Tipo:** conceito. **Apoios recomendados:** nenhum específico registrado. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §1.3, APIs, Array and resizing array implementations, Linked lists e Linked-list implementations; conferir o trecho específico de cada operação.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti01-02"></a>
### TI01-02 — Lista em vetor e capacidade

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Separar tamanho usado e capacidade alocada numa lista sequencial.

**Verificação:** Identificar acessos válidos e espaço ocioso num vetor parcialmente ocupado.

**Tipo:** conceito. **Apoios recomendados:** TI01-01. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §1.3, APIs, Array and resizing array implementations, Linked lists e Linked-list implementations; conferir o trecho específico de cada operação.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti01-03"></a>
### TI01-03 — Busca e percurso sequencial

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Localizar um valor e percorrer uma lista sem ultrapassar seus limites.

**Verificação:** Rastrear os índices visitados em buscas com sucesso e sem sucesso.

**Tipo:** procedimento. **Apoios recomendados:** TI01-01. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §1.3, APIs, Array and resizing array implementations, Linked lists e Linked-list implementations; conferir o trecho específico de cada operação.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti01-04"></a>
### TI01-04 — Inserção em lista sequencial

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Preservar a ordem ao inserir com deslocamento de elementos.

**Verificação:** Mostrar os deslocamentos necessários para inserir no início, meio e fim.

**Tipo:** procedimento. **Apoios recomendados:** TI01-02. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §1.3, APIs, Array and resizing array implementations, Linked lists e Linked-list implementations; conferir o trecho específico de cada operação.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti01-05"></a>
### TI01-05 — Remoção em lista sequencial

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Remover um elemento e atualizar o tamanho lógico da lista.

**Verificação:** Produzir o vetor resultante e contar os deslocamentos de uma remoção.

**Tipo:** procedimento. **Apoios recomendados:** TI01-02. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §1.3, APIs, Array and resizing array implementations, Linked lists e Linked-list implementations; conferir o trecho específico de cada operação.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti01-06"></a>
### TI01-06 — Nós e encadeamento simples

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar conteúdo, referência ao próximo nó e cabeça da lista.

**Verificação:** Reconstruir uma sequência a partir de um desenho de referências.

**Tipo:** conceito. **Apoios recomendados:** TI01-01. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §1.3, APIs, Array and resizing array implementations, Linked lists e Linked-list implementations; conferir o trecho específico de cada operação.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti01-07"></a>
### TI01-07 — Inserção em lista encadeada

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Atualizar referências sem perder o restante da lista.

**Verificação:** Desenhar antes e depois de uma inserção no início e após um nó conhecido.

**Tipo:** procedimento. **Apoios recomendados:** TI01-06. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §1.3, APIs, Array and resizing array implementations, Linked lists e Linked-list implementations; conferir o trecho específico de cada operação.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti01-08"></a>
### TI01-08 — Remoção em lista encadeada

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Tratar cabeça, nó intermediário e último nó numa remoção.

**Verificação:** Explicar quais referências mudam em cada um dos três casos.

**Tipo:** procedimento. **Apoios recomendados:** TI01-06. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §1.3, APIs, Array and resizing array implementations, Linked lists e Linked-list implementations; conferir o trecho específico de cada operação.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti01-09"></a>
### TI01-09 — Listas duplamente encadeadas e circulares

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir os vínculos e condições de parada dessas representações.

**Verificação:** Corrigir um desenho com referência inversa ou fechamento circular inconsistente.

**Tipo:** comparação. **Apoios recomendados:** TI01-06. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §1.3, Linked-List Exercises; localizar os exercícios de listas duplas e circulares antes da leitura dirigida.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti01-10"></a>
### TI01-10 — Contrato de pilha e LIFO

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar push, pop e consulta ao topo com a ordem de saída.

**Verificação:** Calcular o topo e as saídas de uma sequência de operações.

**Tipo:** conceito. **Apoios recomendados:** nenhum específico registrado. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §1.3, APIs: Stack.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti01-11"></a>
### TI01-11 — Pilha em vetor e em nós

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Comparar atualizações, capacidade e memória das duas representações.

**Verificação:** Traçar push e pop nas duas estruturas e identificar a condição de vazia.

**Tipo:** comparação. **Apoios recomendados:** TI01-02, TI01-06, TI01-10. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §1.3, APIs, Array and resizing array implementations, Linked lists e Linked-list implementations; conferir o trecho específico de cada operação.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti01-12"></a>
### TI01-12 — Pilha para aninhamento e avaliação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Aplicar pilhas a parênteses e à avaliação de expressões.

**Verificação:** Mostrar a pilha a cada símbolo de uma expressão curta.

**Tipo:** aplicação. **Apoios recomendados:** TI01-10. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §1.3, exemplo de avaliação de expressões e exercícios; conferir a notação usada.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti01-13"></a>
### TI01-13 — Contrato de fila e FIFO

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar enqueue, dequeue e consulta à frente com a ordem de atendimento.

**Verificação:** Calcular a frente e as saídas de uma sequência de operações.

**Tipo:** conceito. **Apoios recomendados:** nenhum específico registrado. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §1.3, APIs: Queue.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti01-14"></a>
### TI01-14 — Fila encadeada e referências de extremos

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Manter frente e fim inclusive nas transições entre vazia e unitária.

**Verificação:** Desenhar os extremos depois de inserir e retirar o único elemento.

**Tipo:** procedimento. **Apoios recomendados:** TI01-06, TI01-13. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §1.3, APIs, Array and resizing array implementations, Linked lists e Linked-list implementations; conferir o trecho específico de cada operação.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti01-15"></a>
### TI01-15 — Fila circular em vetor

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Usar índices circulares para reaproveitar posições sem deslocar a fila.

**Verificação:** Rastrear uma volta completa dos índices com a convenção de cheia declarada.

**Tipo:** procedimento. **Apoios recomendados:** TI01-02, TI01-13. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §1.3, referência de filas; material dirigido sobre vetor circular a localizar.

**Condição da fonte:** Material específico pendente.

<a id="ti01-16"></a>
### TI01-16 — Escolha da estrutura e custo das operações

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Escolher lista, pilha ou fila conforme acesso, inserção e ordem exigidos.

**Verificação:** Justificar uma escolha e comparar custos sem confundir posição conhecida com busca prévia.

**Tipo:** comparação. **Apoios recomendados:** TI01-04, TI01-08, TI01-10, TI01-13. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §1.3, APIs, Array and resizing array implementations, Linked lists e Linked-list implementations; conferir o trecho específico de cada operação.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.


<a id="ti02"></a>
## TI02 — Matrizes esparsas

Desdobramento de representação e operações, sem exigir bibliotecas numéricas; formatos comprimidos têm material específico pendente.

<a id="ti02-01"></a>
### TI02-01 — Esparsidade e elementos não nulos

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar dimensões e quantidade de valores não nulos à esparsidade.

**Verificação:** Comparar a ocupação de duas matrizes de mesmo tamanho.

**Tipo:** conceito. **Apoios recomendados:** nenhum específico registrado. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §3.5, Sparse vectors and matrices.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti02-02"></a>
### TI02-02 — Representação densa versus esparsa

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Explicar a troca entre valores omitidos e metadados de localização.

**Verificação:** Estimar a memória das duas representações usando tamanhos de campos fornecidos.

**Tipo:** comparação. **Apoios recomendados:** TI02-01. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §3.5, Sparse vectors and matrices e exercício Sparse matrices; a página está em construção.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti02-03"></a>
### TI02-03 — Vetor esparso por pares índice–valor

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Representar apenas posições significativas de um vetor.

**Verificação:** Converter um vetor curto para pares e reconstituí-lo sem perder posições.

**Tipo:** procedimento. **Apoios recomendados:** TI02-01. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §3.5, SparseVector.java descrito em Sparse vectors and matrices.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti02-04"></a>
### TI02-04 — Consulta, atualização e remoção do zero

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Definir o resultado de posições ausentes e a atualização para valor zero.

**Verificação:** Rastrear get e set sem manter entradas desnecessárias de valor zero.

**Tipo:** procedimento. **Apoios recomendados:** TI02-03. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §3.5, Sparse vectors and matrices e exercício Sparse matrices; a página está em construção.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti02-05"></a>
### TI02-05 — Matriz por coordenadas de linha e coluna

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Representar entradas não nulas por triplas de coordenadas e valor.

**Verificação:** Converter uma matriz pequena e identificar duplicatas de coordenadas.

**Tipo:** procedimento. **Apoios recomendados:** TI02-01. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §3.5, exercício Sparse matrices; formato COO específico a localizar.

**Condição da fonte:** Material específico pendente.

<a id="ti02-06"></a>
### TI02-06 — Armazenamento comprimido por linhas e colunas

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Ler os vetores de valores, índices e limites em CSR e CSC.

**Verificação:** Reconstruir uma matriz pequena a partir de CSR e de CSC e explicar a diferença entre os respectivos vetores de limites.

**Tipo:** procedimento. **Apoios recomendados:** TI02-05. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §3.5 é referência do tema; material de CSR e CSC ainda não selecionado.

**Condição da fonte:** Material específico pendente.

<a id="ti02-07"></a>
### TI02-07 — Percurso por linha e por coluna

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar a representação ao custo de acessar linhas e colunas.

**Verificação:** Indicar quais entradas precisam ser percorridas numa consulta localizada.

**Tipo:** comparação. **Apoios recomendados:** TI02-05. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §3.5, Sparse vectors and matrices e exercício Sparse matrices; a página está em construção.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti02-08"></a>
### TI02-08 — Soma de matrizes esparsas

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Combinar coordenadas e eliminar entradas cujo resultado seja zero.

**Verificação:** Calcular uma soma pequena usando apenas as posições presentes.

**Tipo:** procedimento. **Apoios recomendados:** TI02-04, TI02-05. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §3.5, exercício Sparse matrices, operação de adição.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti02-09"></a>
### TI02-09 — Produto escalar e multiplicação esparsa

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar coincidência de índices ao cálculo de produtos.

**Verificação:** Traçar um produto escalar e uma entrada de produto matricial.

**Tipo:** procedimento. **Apoios recomendados:** TI02-03, TI02-05. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §3.5, Sparse vectors and matrices e exercício Sparse matrices.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti02-10"></a>
### TI02-10 — Aplicações e limites da representação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Reconhecer situações em que metadados e padrões de acesso anulam a economia.

**Verificação:** Justificar representação densa ou esparsa em um caso de grafo ou tabela numérica.

**Tipo:** aplicação. **Apoios recomendados:** TI02-02, TI02-07. **Relações:** TI04.

**Referências:** T02 — §3.5, Sparse vectors and matrices e exercício Sparse matrices; a página está em construção.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.


<a id="ti03"></a>
## TI03 — Árvores de busca e balanceadas

BST, árvores 2–3 e red-black têm referência localizada; AVL é desdobramento de árvores balanceadas com leitura dirigida pendente; índices de SGBD permanecem em TI17.

<a id="ti03-01"></a>
### TI03-01 — Vocabulário e forma de uma árvore

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Identificar raiz, pai, filho, folha, profundidade e altura.

**Verificação:** Anotar esses elementos numa árvore desenhada com a convenção de altura declarada.

**Tipo:** conceito. **Apoios recomendados:** nenhum específico registrado. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §§3.2–3.3, Binary Search Trees e Balanced Search Trees; conferir a operação específica.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti03-02"></a>
### TI03-02 — Invariante de árvore binária de busca

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar chaves de subárvores à chave do nó.

**Verificação:** Localizar a violação de ordenação em uma BST candidata.

**Tipo:** conceito. **Apoios recomendados:** TI03-01. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §3.2, definição de binary search tree.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti03-03"></a>
### TI03-03 — Busca em BST

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Decidir a subárvore a visitar em cada comparação.

**Verificação:** Registrar o caminho de busca bem-sucedida e malsucedida.

**Tipo:** procedimento. **Apoios recomendados:** TI03-02. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §§3.2–3.3, Binary Search Trees e Balanced Search Trees; conferir a operação específica.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti03-04"></a>
### TI03-04 — Inserção e tratamento de chaves repetidas

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Inserir mantendo o invariante e uma política explícita para repetição.

**Verificação:** Construir uma BST a partir de uma sequência e explicar a chave repetida.

**Tipo:** procedimento. **Apoios recomendados:** TI03-02. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §§3.2–3.3, Binary Search Trees e Balanced Search Trees; conferir a operação específica.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti03-05"></a>
### TI03-05 — Percursos pré-ordem, em ordem e pós-ordem

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir momento de visitar o nó em cada percurso.

**Verificação:** Produzir as três sequências e relacionar em ordem à ordenação das chaves.

**Tipo:** procedimento. **Apoios recomendados:** TI03-01, TI03-02. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §§3.2–3.3, Binary Search Trees e Balanced Search Trees; conferir a operação específica.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti03-06"></a>
### TI03-06 — Mínimo, máximo, sucessor e predecessor

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Localizar extremos e vizinhos na ordem de chaves.

**Verificação:** Determinar sucessor com e sem subárvore direita.

**Tipo:** procedimento. **Apoios recomendados:** TI03-02. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §§3.2–3.3, Binary Search Trees e Balanced Search Trees; conferir a operação específica.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti03-07"></a>
### TI03-07 — Remoção de folha ou de nó com um filho

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Reconectar a árvore mantendo todas as chaves remanescentes.

**Verificação:** Desenhar a árvore após cada um desses dois tipos de remoção.

**Tipo:** procedimento. **Apoios recomendados:** TI03-02. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §§3.2–3.3, Binary Search Trees e Balanced Search Trees; conferir a operação específica.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti03-08"></a>
### TI03-08 — Remoção de nó com dois filhos

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Usar sucessor ou predecessor para preservar a propriedade de busca.

**Verificação:** Traçar a substituição e a remoção auxiliar num exemplo.

**Tipo:** procedimento. **Apoios recomendados:** TI03-06, TI03-07. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §§3.2–3.3, Binary Search Trees e Balanced Search Trees; conferir a operação específica.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti03-09"></a>
### TI03-09 — Altura, degeneração e complexidade

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar altura ao número de comparações de busca e atualização.

**Verificação:** Comparar uma árvore quase linear e uma balanceada com o mesmo número de nós.

**Tipo:** comparação. **Apoios recomendados:** TI03-03, TI03-04. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §§3.2–3.3, Binary Search Trees e Balanced Search Trees; conferir a operação específica.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti03-10"></a>
### TI03-10 — Rotações de árvore

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Transformar ligações locais sem alterar a sequência em ordem.

**Verificação:** Executar uma rotação simples e verificar a ordem antes e depois.

**Tipo:** procedimento. **Apoios recomendados:** TI03-02, TI03-05. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §3.3, Implementation; conferir convenção das rotações.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti03-11"></a>
### TI03-11 — Árvores 2–3 e divisão de nós

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar ocupação dos nós e divisão à manutenção da altura uniforme.

**Verificação:** Traçar uma inserção com divisão e eventual criação de nova raiz.

**Tipo:** procedimento. **Apoios recomendados:** TI03-09. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §3.3, 2-3 search trees.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti03-12"></a>
### TI03-12 — Invariantes e inserção em red-black

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Reconhecer vínculos vermelhos e regras da variante adotada pela fonte.

**Verificação:** Anotar rotações e mudanças de cor em uma inserção red-black da fonte.

**Tipo:** procedimento. **Apoios recomendados:** TI03-10, TI03-11. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §3.3, Red-black BSTs e Implementation; variante LLRB, não todas as variantes.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti03-13"></a>
### TI03-13 — Balanceamento AVL

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar fatores de balanceamento às rotações simples e duplas.

**Verificação:** Classificar um desequilíbrio e desenhar sua correção com convenção explícita.

**Tipo:** procedimento. **Apoios recomendados:** TI03-09, TI03-10. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §3.3 cobre outras árvores balanceadas; texto específico sobre AVL a localizar.

**Condição da fonte:** Material específico pendente.

<a id="ti03-14"></a>
### TI03-14 — Comparação das árvores de busca

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Comparar BST, 2–3, red-black e AVL quanto a invariantes e garantias de altura.

**Verificação:** Escolher a propriedade correta para cada família sem atribuir regra AVL à red-black.

**Tipo:** comparação. **Apoios recomendados:** TI03-09, TI03-11, TI03-12, TI03-13. **Relações:** TI17.

**Referências:** T02 — §§3.2–3.3, Binary Search Trees e Balanced Search Trees; conferir a operação específica.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.


<a id="ti04"></a>
## TI04 — Grafos: conceitos, aplicações, representações e algoritmos

Estudo de conceitos e execução manual de algoritmos em grafos pequenos; não inclui otimização de redes avançada.

<a id="ti04-01"></a>
### TI04-01 — Vértices, arestas e tipos de grafo

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir grafos dirigidos, não dirigidos, ponderados e simples.

**Verificação:** Modelar um cenário curto e declarar o significado dos vértices e arestas.

**Tipo:** conceito. **Apoios recomendados:** nenhum específico registrado. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §§4.1–4.2, Graphs, Digraphs e Glossary.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti04-02"></a>
### TI04-02 — Graus, caminhos e ciclos

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar incidência e sequências de vértices à estrutura do grafo.

**Verificação:** Calcular graus e identificar caminho, ciclo e ausência de ligação.

**Tipo:** procedimento. **Apoios recomendados:** TI04-01. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §§4.1–4.4, grafos não dirigidos, dirigidos, árvores geradoras mínimas e caminhos mínimos.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti04-03"></a>
### TI04-03 — Lista de adjacência

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Representar vizinhos e pesos por vértice.

**Verificação:** Converter um desenho em listas com direção e duplicação corretas.

**Tipo:** procedimento. **Apoios recomendados:** TI04-01. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §§4.1–4.2, Graph representation.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti04-04"></a>
### TI04-04 — Matriz de adjacência

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Representar presença ou peso de arestas por pares de vértices.

**Verificação:** Construir uma matriz distinguindo ausência de aresta de peso zero.

**Tipo:** procedimento. **Apoios recomendados:** TI04-01. **Relações:** TI02.

**Referências:** T02 — §§4.1–4.4, grafos não dirigidos, dirigidos, árvores geradoras mínimas e caminhos mínimos.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti04-05"></a>
### TI04-05 — Escolha da representação

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Comparar acesso a arestas, percurso de vizinhos e memória.

**Verificação:** Escolher representação para um grafo esparso e outro denso justificando a operação dominante.

**Tipo:** comparação. **Apoios recomendados:** TI04-03, TI04-04. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §§4.1–4.4, grafos não dirigidos, dirigidos, árvores geradoras mínimas e caminhos mínimos.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti04-06"></a>
### TI04-06 — Busca em profundidade

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Rastrear exploração, marcação e retorno de DFS.

**Verificação:** Executar DFS com ordem de vizinhos declarada e produzir a árvore de busca.

**Tipo:** procedimento. **Apoios recomendados:** TI04-03. **Relações:** TI01.

**Referências:** T02 — §4.1, Depth-first search.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti04-07"></a>
### TI04-07 — Busca em largura

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar a fila à exploração por camadas.

**Verificação:** Executar BFS e calcular distâncias em número de arestas.

**Tipo:** procedimento. **Apoios recomendados:** TI04-03. **Relações:** TI01.

**Referências:** T02 — §4.1, Breadth-first search.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti04-08"></a>
### TI04-08 — Componentes conexas

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Separar conjuntos de vértices alcançáveis em grafo não dirigido.

**Verificação:** Rotular componentes e explicar por que uma busca isolada não visita todo o grafo.

**Tipo:** procedimento. **Apoios recomendados:** TI04-06. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §4.1, Connected components.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti04-09"></a>
### TI04-09 — Alcançabilidade e componentes fortes

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir chegar de um vértice a outro e alcançar mutuamente.

**Verificação:** Particionar um digrafo pequeno em componentes fortemente conexas.

**Tipo:** procedimento. **Apoios recomendados:** TI04-01, TI04-06. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §4.2, Reachability in digraphs e Strong connectivity.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti04-10"></a>
### TI04-10 — Detecção de ciclos

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Reconhecer por que a direção modifica a detecção de ciclos.

**Verificação:** Rastrear um caso dirigido e um não dirigido sem confundir retorno ao pai com ciclo.

**Tipo:** procedimento. **Apoios recomendados:** TI04-06. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §§4.1–4.4, grafos não dirigidos, dirigidos, árvores geradoras mínimas e caminhos mínimos.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.

<a id="ti04-11"></a>
### TI04-11 — Ordenação topológica de DAG

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Representar precedências por uma ordem compatível.

**Verificação:** Produzir uma ordem válida e demonstrar impossibilidade quando há ciclo.

**Tipo:** procedimento. **Apoios recomendados:** TI04-10. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §4.2, Cycles and DAGs.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti04-12"></a>
### TI04-12 — Árvore geradora e propriedade do corte

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Separar conectividade mínima e minimização do peso total.

**Verificação:** Reconhecer uma árvore geradora e uma aresta segura em um corte dado.

**Tipo:** conceito. **Apoios recomendados:** TI04-01. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §4.3, Minimum spanning tree e Underlying principles.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti04-13"></a>
### TI04-13 — Algoritmo de Prim

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Construir uma árvore geradora mínima expandindo uma componente.

**Verificação:** Traçar escolhas de Prim e somar o peso da árvore obtida.

**Tipo:** procedimento. **Apoios recomendados:** TI04-12. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §4.3, Prim's algorithm.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti04-14"></a>
### TI04-14 — Algoritmo de Kruskal

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Selecionar arestas em ordem de peso sem criar ciclos.

**Verificação:** Traçar inclusões e rejeições até obter uma árvore ou floresta geradora.

**Tipo:** procedimento. **Apoios recomendados:** TI04-10, TI04-12. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §4.3, Kruskal's algorithm.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti04-15"></a>
### TI04-15 — Caminhos mínimos e Dijkstra

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Relacionar relaxamento à construção de distâncias com pesos não negativos.

**Verificação:** Executar Dijkstra e justificar a restrição de pesos do exemplo.

**Tipo:** procedimento. **Apoios recomendados:** TI04-03. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §4.4, Relaxation e Dijkstra's algorithm.

**Condição da fonte:** Trecho localizado; aula e correção ainda a validar.

<a id="ti04-16"></a>
### TI04-16 — Pesos negativos e Bellman–Ford

**Detalhamento:** 10 recortes explicados.

**Objetivo:** Distinguir aresta negativa de ciclo negativo que afeta um caminho.

**Verificação:** Traçar relaxamentos num caso pequeno e indicar quando não há mínimo finito.

**Tipo:** procedimento. **Apoios recomendados:** TI04-15. **Relações:** nenhuma adicional registrada.

**Referências:** T02 — §4.4, Shortest paths in general edge-weighted digraphs; conferir variante Bellman–Ford.

**Condição da fonte:** Referência do tema; cobertura específica a conferir.
