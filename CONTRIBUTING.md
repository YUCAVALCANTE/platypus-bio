# Como contribuir

1. Abra uma issue contando o que quer mudar.
2. Faça um fork, crie uma branch com nome descritivo e mande um pull request para a `main`, dizendo o que muda e como testar.
3. Missões ficam em `ferramentas/ato1.py` a `ato4.py`; o projeto, em `ferramentas/projeto_final.py`. Depois de editar:

   ```sh
   python3 ferramentas/gerar_conteudo.py
   python3 ferramentas/gerar_paginas.py
   python3 ferramentas/conferir_respostas.py
   python3 ferramentas/conferir_codigo.py
   node ferramentas/conferir_bancadas.mjs
   ```

   Nunca edite à mão `conteudo/jogo.json`, `index.html`, `ementa/`, `aulas/` ou `404.html`. Ao mudar `css/`, suba `V` em `gerar_paginas.py`.
4. Rode os testes do README. O check `conteudo` precisa passar.

## Regras de conteúdo

- Todo texto em português e inglês. Linguagem simples; termo técnico explicado na hora.
- Código é escrito uma vez, com nomes em português; o inglês sai do glossário de `ferramentas/conteudo.py`. Palavra nova precisa entrar lá.
- Todo exercício de Python tem um começo que falha e uma solução que passa, nos dois idiomas. Todo exercício próprio (fita, lente, pilha, alinhamento, árvore, bancada) tem uma solução conferida pelas contas de verdade.
- Número que aparece numa explicação sai de uma conta que dá para repetir com os dados do repositório, nunca de cabeça.
- Certo e errado se dizem com símbolo e tipo de contorno. Cada base tem letra, cor e textura.
- Número citado vai com fonte em `js/jogo/paginas.js`.
- Nada de diagnóstico, DNA de pessoas reais, técnica de laboratório, edição de organismos ou agente perigoso. Variante humana é sempre inventada, e o texto diz isso.

O currículo segue o [GDD do Platypus.bio](https://github.com/YUCAVALCANTE/code-fauna/blob/main/docs/gdd/platypus-bio.md).

Ao contribuir, você concorda em licenciar o código sob AGPL-3.0 e o conteúdo sob CC BY-NC-SA 4.0.
