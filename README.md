# SuperLearn Export

Material de estudo em português: 1.505 lousas em seis trilhas, com mapa de tópicos e referências das fontes. Cada lousa traz objetivo, síntese para o caderno, explicação, exemplo resolvido, erro comum e as citações que sustentam o texto.

| Trilha | Conteúdo | Lousas | Fontes |
| --- | --- | ---: | ---: |
| [Analista de Sistemas · Ribeirão Preto](trilhas/analista-sistemas-ribeirao-preto/README.md) | Português, Matemática, Estatuto do Servidor e Tecnologia da Informação (edital CP 03/2024). | 324 | 81 |
| [Escrevente Técnico Judiciário · TJSP](trilhas/escrevente-tjsp/README.md) | Direito, Português, Matemática, Informática, Raciocínio Lógico e Atualidades (VUNESP). | 91 | 139 |
| [Inglês · do Pré-A1 ao B2 (QECR)](trilhas/ingles-pre-a1-ao-b2/README.md) | Gramática, vocabulário, leitura, compreensão auditiva, escrita, fala e funções comunicativas, com IPA. | 231 | 60 |
| [Educação Básica · BNCC e ENEM](trilhas/educacao-basica-bncc-enem/README.md) | Da Educação Infantil ao Ensino Médio, pelas habilidades da BNCC e pela matriz do ENEM. | 50 | 82 |
| [Analista Legislativo, Informática · Câmara de Sertãozinho](trilhas/analista-legislativo-informatica-sertaozinho/README.md) | Tecnologia da Informação, legislação, Português e Matemática (VUNESP, edital 002/2026). | 296 | 223 |
| [Analista Judiciário, Análise de Sistemas · TRF3](trilhas/analista-judiciario-ti-trf3/README.md) | Engenharia de software, banco de dados, segurança, DevOps, governança, normativos do Judiciário, Português e lógica (Vunesp, edital 01/2026). | 513 | 264 |

## Como usar

Abra a trilha e escolha uma lousa. O arquivo `.md` é para ler; o `.json` ao lado tem o mesmo conteúdo em campos, para programas.

```
trilhas/<trilha>/
  README.md       índice das lousas
  lousas/<área>/  uma lousa por código, em .md e .json
  topicos.json    temas e subtemas, com objetivo e forma de verificação
  recortes.csv    divisão mais fina dos subtemas (separador: ponto e vírgula)
  FONTES.md       referências, versão, direitos e links (também em fontes.json)
  apoio/          resumos e guias, quando a trilha tem
originais/        arquivos das fontes que podem ser redistribuídos
```

Os scripts pedem só Python 3.9 ou mais novo:

```sh
python3 scripts/verificar.py
python3 scripts/baixar_fontes.py escrevente-tjsp --fonte J01
```

O primeiro confere a integridade do repositório. O segundo baixa as fontes dos sites de origem para `fontes-baixadas/` e avisa quando o arquivo mudou desde a consulta.

## Limites

- As lousas foram geradas e revisadas com apoio de inteligência artificial, só com base nos trechos citados. Podem conter erros. Cada uma lista o que as fontes não cobriram, em "Limites e pontos a conferir".
- Leis, editais e normas mudam. Confira a redação vigente na fonte oficial.
- Várias lousas da trilha de Sertãozinho são reaproveitadas de outras trilhas.
- Este projeto não tem vínculo com bancas, tribunais, câmaras, prefeituras ou editoras citados.
- "O Estudante", "Alex", "Marina" e as situações dos exemplos são fictícios.

## Direitos

As citações pertencem aos seus autores e aparecem em trechos curtos, com atribuição. Citações longas de fontes sem licença aberta foram abreviadas, com a marca `[…]`. Os arquivos originais com permissão clara de redistribuição estão em [originais/](originais/README.md), cada um sob a própria licença. A mesma página lista as fontes que ficaram fora e o motivo.

Os dados em `trilhas/educacao-basica-bncc-enem/bncc/` vêm de bncc.dev, mantido pela Profy, sob CC BY 4.0 ([licença](trilhas/educacao-basica-bncc-enem/bncc/LICENSE-dados.md)).

O material próprio deste projeto (texto das lousas, tópicos, resumos de apoio e scripts) está sob [CC BY-SA 4.0](LICENSE): você pode copiar, adaptar e redistribuir, inclusive para fins comerciais, desde que dê crédito ao SuperLearn Export, indique as mudanças e mantenha a mesma licença. Ela não cobre as citações nem outros materiais de terceiros, que seguem a licença de cada fonte.

Se você é titular de algum trecho e quer a remoção, abra uma issue.
