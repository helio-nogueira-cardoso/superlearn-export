# TI14 — Chaves, integridade e álgebra relacional

Síntese didática autoral com exemplos fictícios. Usa a semântica de conjuntos
da álgebra relacional clássica, salvo indicação expressa de SQL. Não é questão
oficial nem registro de desempenho. O recorte não esgota TI14.

## 1. Chaves: unicidade e minimalidade

Uma superchave identifica cada tupla em qualquer instância válida da relação.
Uma chave candidata é uma superchave mínima: nenhum subconjunto próprio
preserva essa garantia. Mínima não significa ter a menor quantidade de
atributos entre todas as chaves candidatas. A chave primária é uma candidata
escolhida para esse papel.

Considere `FUNCIONARIO(empresa_id, matricula, email)`, com matrícula única
dentro da empresa e e-mail único globalmente. São candidatas tanto `{email}`
quanto `{empresa_id, matricula}`. Ter empresas distintas na amostra atual não
torna `{empresa_id}` uma chave: dois funcionários podem pertencer à mesma empresa.

## 2. Integridade referencial e regra de negócio

Em `CHAMADO(id, empresa_id, responsavel_email)`, duas referências independentes
podem assegurar que a empresa existe e que o funcionário existe. Elas não
garantem que esse funcionário pertence à empresa do chamado.

Se a regra exige esse vínculo, uma modelagem possível é:

```text
CHAMADO(id, empresa_id, matricula_responsavel)
FOREIGN KEY (empresa_id, matricula_responsavel)
    REFERENCES FUNCIONARIO(empresa_id, matricula)
```

A referência composta exige que os valores apareçam juntos na mesma tupla
referenciada. Para responsável obrigatório em SQL, também é preciso tratar
a nulabilidade das colunas; a referência sozinha não obriga seu preenchimento.

## 3. Atualização válida não garante preservação da identidade

Se Ana é identificada por `(10, 7)` e Bruno por `(20, 7)`, alterar a empresa
de um chamado de 10 para 20 mantendo a matrícula 7 pode satisfazer a chave
estrangeira e, ao mesmo tempo, trocar seu responsável de Ana para Bruno.

Com o cadastro de funcionários inalterado, não se pode simultaneamente mover
o chamado para a empresa 20, manter Ana e exigir que o responsável pertença
à empresa do chamado. As três condições são incompatíveis nesse cenário.

## 4. Seleção, projeção e existência

- `σ condição(R)` seleciona tuplas e conserva os atributos.
- `π atributos(R)` conserva os atributos indicados e elimina tuplas repetidas.
- Em operações compostas, interpretar primeiro a expressão interna.

Considere `MATRICULA(aluno_id, disciplina, nota)`:

| aluno_id | disciplina | nota |
| --- | --- | ---: |
| 1 | BD | 8 |
| 1 | Redes | 4 |
| 2 | BD | 7 |
| 2 | Redes | 9 |
| 3 | Redes | 5 |

`π aluno_id(σ nota >= 7(MATRICULA))` resulta em `{(1), (2)}`: alunos com
pelo menos uma aprovação. A expressão não exige aprovação em todas as disciplinas.

## 5. Ausência de reprovação e existência de matrícula

Suponha que `ALUNO` também contenha o aluno 4, sem matrícula. Então:

```text
π aluno_id(ALUNO) − π aluno_id(σ nota < 7(MATRICULA))
```

retorna `{(2), (4)}`. O aluno 4 não possui reprovação registrada, mas tampouco
possui matrícula. Para exigir pelo menos uma matrícula e nenhuma reprovação:

```text
π aluno_id(MATRICULA) − π aluno_id(σ nota < 7(MATRICULA))
```

O resultado é `{(2)}`. Interpretá-lo como aprovação em todas as disciplinas
pressupõe notas finais conhecidas, aprovação a partir de 7 e registros completos.
Notas ausentes ou outros estados acadêmicos exigem regras adicionais.

## 6. Junção: conferir toda a condição

Considere funcionários `(10, 7, Ana)`, `(20, 7, Bruno)` e `(10, 8, Antonio)`,
e chamados `(101, 10, 7)`, `(102, 20, 7)` e `(103, 10, 8)`.
Associar apenas pelo número de matrícula produz cinco pares:

```text
(101, Ana), (101, Bruno), (102, Ana), (102, Bruno), (103, Antonio)
```

Os pares `(101, Bruno)` e `(102, Ana)` são indevidos. A condição correta é:

```text
C.empresa_id = F.empresa_id
AND C.matricula_responsavel = F.matricula
```

Projetar somente o identificador do chamado pode esconder associações
indevidas. Eliminar informação da saída não corrige a condição da junção.

## 7. Uma junção correta também pode multiplicar medidas

Dois chamados distintos, cada um com 3 horas, pertencem ao mesmo funcionário,
que tem dois telefones. A junção dos chamados com os telefones produz quatro
tuplas completas distintas. Somar a coluna de horas desse resultado dá 12,
embora os chamados totalizem 6 horas.

Projetar somente `horas` produz `{(3)}` na álgebra de conjuntos e perde a
distinção entre os dois chamados. Projetar `(id, horas)` preserva essa
identidade e produz `{(101, 3), (102, 3)}`. Se os telefones não participam da
regra do relatório, somar diretamente os chamados evita essa multiplicação.
Se a junção também filtrar chamados, é preciso preservar esse filtro.

Em SQL, `SELECT` conserva duplicatas por padrão. `SELECT DISTINCT` elimina
linhas iguais nos atributos selecionados; `DISTINCT horas` não significa
“uma linha por chamado”. Ver a [documentação do PostgreSQL, §7.3.3](https://www.postgresql.org/docs/current/queries-select-lists.html#QUERIES-DISTINCT).

## 8. Junção natural e alteração do esquema

A junção natural compara todos os atributos de mesmo nome. Ao adicionar
uma coluna homônima, pode-se alterar silenciosamente a condição da junção.

Considere `CLIENTE(cliente_id, nome, situacao)` com `(1, Ana, ativo)` e
`(2, Bruno, inativo)`. Inicialmente, `PEDIDO(pedido_id, cliente_id)` contém
`(101, 1)`, `(102, 1)` e `(103, 2)`. O único atributo comum é `cliente_id`.

Se `PEDIDO` ganhar `situacao`, com valores `ativo`, `finalizado` e `ativo`
respectivamente, a junção natural passa a exigir simultaneamente:

```text
CLIENTE.cliente_id = PEDIDO.cliente_id
AND CLIENTE.situacao = PEDIDO.situacao
```

Somente o pedido 101 permanece, embora situação do cliente e situação do
pedido tenham significados diferentes. Uma junção explícita apenas por
`cliente_id` preserva as três associações pretendidas.

Ainda é necessário aplicar a projeção solicitada: se a saída pede apenas
`(pedido_id, nome)`, o resultado da junção natural modificada é `{(101, Ana)}`,
sem os demais atributos da tupla intermediária.

## Fontes e limites

Base: Silberschatz, Korth e Sudarshan, *Database System Concepts*, 7ª edição,
slides dos autores: [capítulo 2](https://www.db-book.com/slides-dir/PDF-dir/ch2.pdf),
relações/chaves, seleção, projeção, junção e diferença; e
[capítulo 4](https://www.db-book.com/slides-dir/PDF-dir/ch4.pdf),
junção natural (4.4 e 4.9) e integridade referencial (4.40–4.43).
Trechos e exemplos delimitados conferidos em 25/09/2026.

Os exemplos e cálculos deste resumo são autorais. As cópias integrais das
fontes permanecem na biblioteca pessoal; os links permitem consultar a origem.
Esta síntese não certifica cobertura integral do edital nem domínio do conteúdo.
