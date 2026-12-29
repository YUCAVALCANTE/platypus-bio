# Platypus.bio

**Leia. Alinhe. Questione.** · *Read it. Align it. Question it.*

Jogo gratuito e bilíngue (PT/EN) para aprender **bioinformática e DNA** do zero: ler as quatro letras, traduzir para proteína, tratar FASTA e FASTQ em Python, medir qualidade, alinhar (Needleman-Wunsch e Smith-Waterman), procurar com BLAST, montar árvores, medir genes em uso, classificar variantes e cuidar de quem doou a amostra. É o 47º jogo da [Code Fauna](https://yucavalcante.com/code-fauna/).

- Jogar: https://yucavalcante.com/platypus-bio/
- Ementa: https://yucavalcante.com/platypus-bio/ementa/
- Aulas para ler, sem JavaScript: https://yucavalcante.com/platypus-bio/aulas/

## O que tem

- 12 mundos, 36 missões, um caso novo em cada uma e um projeto final com nota. Cerca de 16 horas.
- **Fita, lente, pilha, alinhamento e árvore**: cinco exercícios próprios, todos com botões (dedo, mouse ou teclado).
- **Bancada**: preveja, escolha a configuração, rode e leia o caderno. As contas são feitas na hora, no navegador.
- **Python** rodando no navegador (Pyodide). NumPy e Biopython baixam sozinhos quando o código os importa.
- **Oficina livre**: traduzir nos seis quadros, alinhar duas espécies e comparar as 21 do acervo, com arquivos para levar.
- Certificado, revisão espaçada, "Já sei um pouco" e conta opcional.

As sequências são mitocôndrias de 21 espécies, do NCBI RefSeq, com o número de acesso em `conteudo/sequencias.json`. O museu, as pessoas e **todas as variantes humanas** são inventados. O jogo não dá diagnóstico, não interpreta exames e não recebe DNA de ninguém.

## Como mexer

Site estático, sem etapa de build. Para abrir: `python3 -m http.server 8765` na raiz.

| Onde | O quê |
| --- | --- |
| `ferramentas/ato1.py` a `ato4.py`, `projeto_final.py` | missões e projeto, nos dois idiomas |
| `ferramentas/gerar_conteudo.py`, `gerar_paginas.py` | escrevem `conteudo/jogo.json`, a página do jogo, a ementa e as aulas |
| `ferramentas/gerar_dados.py` | refaz `conteudo/sequencias.json` a partir do NCBI |
| `ferramentas/arte/` | desenha cenas, personagens e peças como cortes de tecido corados |
| `js/jogo/bio.js` | tradução, alinhamento, árvore, estatística e as contas das bancadas |
| `js/jogo/laminas.js`, `bancada.js`, `oficina.js` | os exercícios próprios e a oficina livre |

## Testes

```sh
python3 ferramentas/gerar_conteudo.py --conferir && python3 ferramentas/gerar_paginas.py --conferir
python3 ferramentas/conferir_respostas.py && python3 ferramentas/conferir_codigo.py && node ferramentas/conferir_bancadas.mjs
mkdir -p code-fauna/js && echo "// vazio" > code-fauna/js/medicao.js
npm install --no-save playwright axe-core && python3 -m http.server 8765 &
node testes/esquema.mjs && node testes/jogo.mjs && node testes/conta.mjs && node testes/acessibilidade.mjs
```

## Licenças

Código sob AGPL-3.0 (`LICENSE`); conteúdo educacional e arte sob CC BY-NC-SA 4.0 (`LICENSE-CONTEUDO`). Fontes tipográficas sob SIL OFL (`fontes/`). Nome e logo seguem a política de marca da Code Fauna.
