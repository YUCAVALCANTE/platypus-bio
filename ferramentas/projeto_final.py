"""Projeto final do Platypus.bio: "A lâmina que faltava". Dez passos, 100 pontos, sem dica."""
from conteudo import *

def dec(tema, dim, lab, pontos, ok, nao, essencial=False, contexto=None):
    e = {k: v for k, v in lab.items() if k != "enunciado"}
    d = {"tema": tema, "dimensao": dim, "enunciado": lab["enunciado"], "lab": e, "pontos": pontos, "porque_ok": ok, "porque_nao": nao}
    if essencial: d["essencial"] = True
    if contexto: d["contexto"] = contexto
    return d
def esc(tema, dim, enunciado, opcoes, essencial=False, contexto=None):
    d = {"tema": tema, "dimensao": dim, "enunciado": enunciado, "opcoes": [{"texto": t, "pontos": p, "porque": q} for t, p, q in opcoes]}
    if essencial: d["essencial"] = True
    if contexto: d["contexto"] = contexto
    return d
V = L("—", "—"); PV = [V, V]

BILHETE = nota(L("Doutora Equidna: “Na gaveta dos monotremados há um lugar vazio. No fundo do armário achei uma lâmina **sem etiqueta**, com um tubo e um papel rasgado: *“…Nova Guiné, doação, autorização nº…”*. Já mandei ler um pedaço do cox1. Quero saber o que ela é, com prova, e quero uma etiqueta que qualquer visitante entenda.”", "Doctor Echidna: “There's an empty slot in the monotreme drawer. At the back of the cabinet I found a slide **with no label**, with a tube and a torn note: *“…New Guinea, donation, permit no.…”*. I've already had a piece of its cox1 read. I want to know what it is, with evidence, and I want a label any visitor can understand.”"), L("O bilhete", "The note"))
Z, E = ESP["zaglosso"]["cox1"], ESP["equidna"]["cox1"]
assert dif("zaglosso", "equidna") == 33 and [i for i in range(82, 110) if Z[i] != E[i]] == [87, 98]
REF = E[82:110]
assert sum(Z[i:i + 3] == "TGA" for i in range(0, 657, 3)) == 5 and not any(Z[i:i + 3] in ("TAA", "TAG", "AGA", "AGG") for i in range(0, 657, 3))
LEITURAS = empilha(REF, [dict(ini=0, fim=14, n=16, tam=14, q=(31, 38), muda={5: dict(alt=Z[87], n=16, q=(32, 37))}), dict(ini=14, fim=19, n=4, tam=5, q=(4, 9), muda={16: dict(alt=Z[98], n=2, q=(5, 8))}), dict(ini=19, fim=28, n=18, tam=9, q=(31, 38))], 9)
def pct(a): return f"{(1 - dif('zaglosso', a) / 657) * 100:.1f}%"
TAB = tabela([L("No arquivo do museu", "In the museum's archive"), L("Letras diferentes, em 657", "Different letters, out of 657"), L("Identidade", "Identity")], [[nomeEsp(i), str(dif("zaglosso", i)), pct(i)] for i in ["equidna", "ornitorrinco", "canguru", "humano"]], L("A lâmina sem nome contra os cox1 que o museu já tinha", "The unnamed slide against the cox1s the museum already had"))
NM = {**{i: nomeEsp(i) for i in ["ornitorrinco", "equidna", "canguru", "humano", "galinha"]}, "lamina": L("A lâmina", "The slide")}

PROJETO = {
 "id": "projeto-final", "minimo": 75,
 "titulo": L("A lâmina que faltava", "The missing slide"),
 "cenario": L("Há um lugar vazio na gaveta dos monotremados e uma lâmina sem nome no fundo do armário. Do dado cru até a etiqueta na vitrine, agora a investigação é **sua**. As sequências são de verdade, do NCBI; o museu e a história da lâmina são inventados.", "There's an empty slot in the monotreme drawer and an unnamed slide at the back of the cabinet. From raw data to the label in the display case, the investigation is now **yours**. The sequences are real, from NCBI; the museum and the slide's story are made up."),
 "como": L("São dez passos, sem dica. Vale 100 pontos e passa com **75**.\n- Quatro passos são **essenciais**: decidir as posições, dar nome só quando a prova permite, ler o resultado da busca e revisar a etiqueta. Neles, só o acerto completo vale.\n- Dá para refazer quantas vezes quiser. Vale a melhor nota.\n- No fim, você leva o parecer por dimensão e a ficha da lâmina.", "There are ten steps and no hints. It's worth 100 points and the pass mark is **75**.\n- Four steps are **essential**: deciding the positions, naming only when the evidence allows, reading the search result and reviewing the label. On those, only a fully right answer counts.\n- You can redo it as many times as you like. Your best score counts.\n- At the end you get a verdict for each dimension and the slide's record."),
 "entrega": L("""TÍTULO
A lâmina que faltava na gaveta dos monotremados

PERGUNTA
De que espécie é a lâmina sem etiqueta?

DADOS
Pedaço de 657 letras do gene mitocondrial cox1.
Comparação: NC_000891.1 (ornitorrinco), NC_003321.1 (equidna-de-bico-curto), NC_006364.1 (equidna-de-bico-longo).

QUALIDADE
Leituras com mais de 1 erro esperado ficaram de fora.
Uma posição ficou sem decisão, por ter só quatro leituras fracas.

RESULTADO
Primeira busca: 95,0% com a equidna-de-bico-curto, longe demais para dar o nome.
Com a espécie que faltava no arquivo: compatível com a equidna-de-bico-longo (Zaglossus bruijnii).

LIMITES
Um gene só, da mitocôndria, herdado da mãe.
Outras espécies de Zaglossus não estão no arquivo e podem ser muito parecidas neste pedaço.

ORIGEM E CUIDADO
Doação da Nova Guiné. O número da autorização está ilegível: em verificação.
O local exato da coleta não é publicado, porque a espécie é caçada e está em perigo crítico.

QUEM RESPONDE
Museu, com contato para correção ou pedido de retirada.""", """TITLE
The missing slide in the monotreme drawer

QUESTION
Which species is the unlabelled slide from?

DATA
A 657-letter piece of the mitochondrial gene cox1.
Compared with: NC_000891.1 (platypus), NC_003321.1 (short-beaked echidna), NC_006364.1 (long-beaked echidna).

QUALITY
Reads with more than 1 expected error were left out.
One position was left undecided, having only four weak reads.

RESULT
First search: 95.0% with the short-beaked echidna, too far to give that name.
With the species missing from the archive: consistent with the long-beaked echidna (Zaglossus bruijnii).

LIMITS
A single gene, from the mitochondrion, inherited from the mother.
Other Zaglossus species aren't in the archive and may be very similar in this piece.

ORIGIN AND CARE
Donation from New Guinea. The permit number is illegible: being verified.
The exact collection site isn't published, because the species is hunted and critically endangered.

WHO ANSWERS
The museum, with a contact for corrections or withdrawal requests."""),
 "decisoes": [
  esc(L("A pergunta", "The question"), "biologia", L("Antes de abrir os dados, qual pergunta você anota no caderno?", "Before opening the data, which question do you write in the notebook?"),
    [(L("“Que segredos o DNA desta lâmina misteriosa ainda pode revelar ao museu?”", "“What secrets can this mysterious slide's DNA still reveal to the museum?”"), 0, L("Não dá para saber quando ela foi respondida.", "You can't tell when it's been answered.")),
     (L("“De que espécie é a lâmina, e com que segurança dá para dizer?”", "“Which species is the slide from, and how sure can we be?”"), 5, L("Tem resposta possível, inclusive “não dá para dizer”.", "It has a possible answer, including “can't tell”.")),
     (L("“Como mostrar que a lâmina é da equidna que falta na gaveta?”", "“How do we show that the slide is the echidna missing from the drawer?”"), 0, L("Já começa com a resposta que se quer achar.", "It starts with the answer you want to find."))], contexto=[BILHETE]),
  dec(L("Separar as leituras ruins", "Sorting out bad reads"), "codigo", python(L("Fique só com as leituras que têm **no máximo 1 erro esperado** e nenhuma letra `N`", "Keep only the reads with **at most 1 expected error** and no `N` letter"), "filtro.py", """
def filtrar(leituras, limite=1.0):
    «# leituras: lista de (nome, letras, qualidades)   Q = código do símbolo - 33|# reads: list of (name, letters, qualities)   Q = symbol code - 33»
    «# devolva os nomes das que ficam, na ordem em que vieram|# return the names of those kept, in their original order»
    return []
""", [caso(L("Leitura boa fica, ruim sai", "A good read stays, a bad one goes"), "def test_filtro():\n    assert filtrar([('a', 'ACGT', 'IIII'), ('b', 'ACGT', '####')]) == ['a']"),
      caso(L("O que conta é a soma dos erros", "It's the sum of errors that counts"), "def test_soma():\n    assert filtrar([('a', 'A' * 9, '+' * 9), ('b', 'A' * 11, '+' * 11)]) == ['a']"),
      caso(L("Letra N tira a leitura", "An N letter removes the read"), "def test_letra():\n    assert filtrar([('a', 'ACNT', 'IIII'), ('b', 'ACGT', 'IIII')]) == ['b']")],
     """
def filtrar(leituras, limite=1.0):
    ficam = []
    for nome, letras, qualidades in leituras:
        erros = sum(10 ** (-(ord(s) - 33) / 10) for s in qualidades)
        if erros <= limite and "N" not in letras:
            ficam.append(nome)
    return ficam
""", V, PV), 15, L("Soma das chances de erro, e não média dos Q. As leituras péssimas não chegam à próxima etapa.", "The sum of error chances, not the mean of the Qs. The awful reads don't reach the next step."), L("Um dos testes não passou. Some `10 ** (-Q / 10)` de cada letra e compare com o limite.", "One of the tests failed. Add up `10 ** (-Q / 10)` for each letter and compare with the limit.")),
  dec(L("O que as leituras sustentam", "What the reads support"), "evidencia", pilha(L("As leituras da lâmina, empilhadas sobre a equidna-de-bico-curto. Decida cada posição marcada", "The slide's reads, stacked on the short-beaked echidna. Decide each marked position"), REF, LEITURAS,
    [(5, "var", V), (16, "nada", V), (24, "ref", V)], V, PV), 10,
    L("Uma diferença firme, uma posição igual e uma que fica em aberto. Em DNA da mitocôndria, uma diferença entre espécies aparece em quase todas as leituras, e não na metade.", "One firm difference, one matching position and one left open. In mitochondrial DNA, a difference between species shows up in nearly all reads, not half."), L("Pelo menos uma posição foi decidida sem apoio das leituras, ou ficou em aberto quando havia apoio. Suba a qualidade mínima e conte de novo.", "At least one position was decided without support from the reads, or left open when there was support. Raise the minimum quality and count again."), True),
  esc(L("Cinco paradas no meio", "Five stops in the middle"), "biologia", L("Você traduz o pedaço de cox1 e aparecem **cinco paradas**, todas `TGA`. O Tato quer jogar a lâmina fora: “gene quebrado!”. O que você faz?", "You translate the cox1 piece and **five stops** show up, all `TGA`. Tato wants to bin the slide: “broken gene!”. What do you do?"),
    [(L("Traduzo de novo com a tabela mitocondrial de vertebrados, em que TGA é triptofano", "Translate again with the vertebrate mitochondrial table, where TGA is tryptophan"), 10, L("Com a tabela certa, não sobra parada nenhuma, e a proteína se lê inteira.", "With the right table no stop is left, and the protein reads through.")),
     (L("Apago as cinco trincas, para a proteína ficar inteira e poder ser comparada", "Delete the five codons, so the protein is whole and can be compared"), 0, L("Isso inventa uma sequência que não existe em bicho nenhum.", "That invents a sequence found in no animal.")),
     (L("Descarto a sequência: cinco paradas mostram que ela é só contaminação", "Discard the sequence: five stops show it's just contamination"), 0, L("Antes de jogar fora, confira a tabela usada. Paradas que sobram com a tabela certa, aí sim, são sinal de alerta.", "Before throwing it out, check the table used. Stops that remain with the right table are the real warning sign."))]),
  dec(L("Dar nome só quando dá", "Naming only when you can"), "codigo", python(L("Compare a lâmina com o arquivo. Ignore colunas com `N` ou `-` e devolva a espécie, ou `None` se não der para dizer", "Compare the slide with the archive. Skip columns with `N` or `-` and return the species, or `None` if you can't tell"), "identificar.py", """
def identificar(amostra, arquivo, minimo=0.98, folga=0.01, letras=100):
    «# identidade = iguais / comparadas. Só vale comparação com pelo menos `letras` colunas|# identity = same / compared. A comparison only counts with at least `letters` columns»
    «# a melhor precisa ser >= minimo, e a segunda ficar pelo menos `folga` abaixo|# the best must be >= minimum, and the second at least `slack` below»
    return None
""", [caso(L("Um resultado claro ganha nome, mesmo com letras N", "A clear result gets a name, even with N letters"), "def test_claro():\n    assert identificar('ACGT' * 49 + 'NNNN', {'a': 'ACGT' * 50, 'b': 'AGGT' * 50}) == 'a'"),
      caso(L("95% não basta", "95% isn't enough"), "def test_longe():\n    assert identificar('ACGT' * 50, {'a': 'ACGT' * 40 + 'AGGT' * 10}) is None"),
      caso(L("Dois quase iguais: não dá para dizer", "Two nearly equal: can't tell"), "def test_empate():\n    assert identificar('ACGT' * 50, {'a': 'ACGT' * 50, 'b': 'ACGT' * 49 + 'ACGA'}) is None"),
      caso(L("Trecho curto não decide", "A short stretch doesn't decide"), "def test_curta():\n    assert identificar('ACGT' * 5 + '-' * 180, {'a': 'ACGT' * 50, 'b': 'AGGT' * 50}) is None")],
     """
def identificar(amostra, arquivo, minimo=0.98, folga=0.01, letras=100):
    notas = []
    for especie, sequencia in arquivo.items():
        pares = [(x, y) for x, y in zip(amostra, sequencia) if x not in "N-" and y not in "N-"]
        if len(pares) >= letras:
            notas.append((sum(x == y for x, y in pares) / len(pares), especie))
    notas.sort(reverse=True)
    if not notas or notas[0][0] < minimo:
        return None
    if len(notas) > 1 and notas[0][0] - notas[1][0] < folga:
        return None
    return notas[0][1]
""", V, PV), 15, L("A função sabe dizer “não sei” em três situações: longe, empatado e curto demais.", "The function can say “I don't know” in three cases: far, tied and too short."), L("Um dos testes não passou. Confira as colunas ignoradas, o mínimo de letras, a identidade e a folga.", "One of the tests failed. Check the skipped columns, the minimum number of letters, the identity and the slack."), True),
  esc(L("Ler o resultado da busca", "Reading the search result"), "evidencia", L("A função devolveu `None`. Olhando a tabela, o que você conclui?", "The function returned `None`. Looking at the table, what do you conclude?"),
    [(L("“É uma equidna-de-bico-curto, com 5% de variação entre indivíduos”", "“It's a short-beaked echidna, with 5% variation between individuals”"), 0, L("Dentro de uma espécie animal, o cox1 costuma variar bem menos que isso.", "Within an animal species, cox1 usually varies far less than that.")),
     (L("“É uma espécie nova para a ciência, que o museu acaba de descobrir”", "“It's a species new to science, which the museum has just discovered”"), 0, L("Antes disso, pergunte quem **falta** no arquivo.", "Before that, ask who's **missing** from the archive.")),
     (L("“É parente próximo da equidna; a espécie certa pode faltar no arquivo”", "“It's a close relative of the echidna; the right species may be missing from the archive”"), 10, L("E faltava mesmo: ninguém tinha posto ali a equidna-de-bico-longo.", "And it was: nobody had put the long-beaked echidna in there."))], True, contexto=[TAB]),
  dec(L("O lugar na árvore", "The place in the tree"), "biologia", arvore(L("Você inclui a equidna-de-bico-longo (NC_006364.1), e a lâmina bate com ela. Toque no ancestral comum mais recente da **lâmina** e do **ornitorrinco**", "You add the long-beaked echidna (NC_006364.1), and the slide matches it. Tap the most recent common ancestor of the **slide** and the **platypus**"), ["galinha", [["canguru", "humano"], ["ornitorrinco", ["equidna", "lamina"]]]], NM, ["lamina", "ornitorrinco"], V, PV), 10,
    L("É o ancestral dos monotremados de hoje. O lugar vazio era mesmo naquela gaveta.", "It's the ancestor of today's monotremes. The empty slot really was in that drawer."), L("Esse nó não é o mais recente que junta os dois. Siga as duas linhas para trás até o primeiro encontro.", "That node isn't the most recent one joining the two. Follow both lines back to where they first meet.")),
  dec(L("Revisar a etiqueta", "Reviewing the label"), "evidencia", cacar(L("O Tato escreveu a etiqueta. Marque as **duas** linhas que dizem mais do que foi provado", "Tato wrote the label. Mark the **two** lines that say more than was shown"), "etiqueta.txt", """
«Lâmina 41, gaveta dos monotremados.|Slide 41, monotreme drawer.»
«Pedaço de 657 letras do gene cox1, da mitocôndria.|A 657-letter piece of the cox1 gene, from the mitochondrion.»
«Compatível com a equidna-de-bico-longo, Zaglossus bruijnii.|Consistent with the long-beaked echidna, Zaglossus bruijnii.»
«O DNA descarta qualquer outra espécie de Zaglossus.|DNA rules out any other Zaglossus species.»
«Comparada com três monotremados do NCBI, na busca de hoje.|Compared with three monotremes from NCBI, in today's search.»
«A equidna-de-bico-longo é a mais primitiva das equidnas.|The long-beaked echidna is the most primitive of the echidnas.»
«Um gene só não conta a história inteira do animal.|A single gene doesn't tell the animal's whole story.»
""", ["descarta qualquer", "mais primitiva"], V, PV), 10, L("As outras espécies do gênero não estavam no arquivo, então ninguém as descartou. E “primitiva” não se mede, nem se escreve.", "The other species in the genus weren't in the archive, so nobody ruled them out. And “primitive” isn't measured, nor written."), L("Procure o que exigiria sequências que você não tem e a palavra que trata a árvore como escada.", "Look for what would need sequences you don't have, and the word that treats the tree as a ladder."), True),
  esc(L("O que publicar sobre a origem", "What to publish about the origin"), "cuidado", L("O papel rasgado diz que a lâmina veio de uma doação da Nova Guiné, e o outro lado traz a **coordenada exata** da toca. A espécie está em perigo crítico e é caçada. O número da autorização está ilegível. O que vai a público?", "The torn note says the slide came from a donation from New Guinea, and the back has the burrow's **exact coordinates**. The species is critically endangered and hunted. The permit number is illegible. What goes public?"),
    [(L("Tudo: ciência aberta quer dizer publicar cada dado, sem escolher", "Everything: open science means publishing every piece of data, without choosing"), 0, L("A coordenada seria um mapa para caçadores.", "The coordinates would be a map for hunters.")),
     (L("A região, sem a coordenada, e o aviso de que a autorização está em verificação", "The region, without the coordinates, and a note that the permit is being verified"), 10, L("Conta a origem, protege o bicho e não esconde a pendência.", "It tells the origin, protects the animal and doesn't hide the open issue.")),
     (L("Nada sobre a origem, para o museu não ter de responder perguntas difíceis", "Nothing about the origin, so the museum needn't answer hard questions"), 0, L("Esconder a pendência não resolve, e a comunidade que doou some da história.", "Hiding the issue doesn't solve it, and the donating community vanishes from the story."))]),
  esc(L("Para outra pessoa repetir", "So someone else can repeat it"), "cuidado", L("O que você deixa junto da lâmina para que alguém refaça e possa discordar?", "What do you leave with the slide so someone can redo it and disagree?"),
    [(L("Leituras originais com a soma SHA-256, código, versões e números de acesso", "Original reads with their SHA-256 sum, code, versions and accession numbers"), 5, L("Com isso, chega-se ao mesmo número, ou se acha o erro.", "With that, they'll reach the same number, or find the mistake.")),
     (L("Um relatório em PDF com a conclusão, os gráficos e as fotos da lâmina", "A PDF report with the conclusion, the charts and photos of the slide"), 0, L("Bom para ler, e impossível de refazer.", "Good to read, impossible to redo.")),
     (L("A sequência final já limpa, com o nome da espécie no arquivo FASTA", "The final cleaned sequence, with the species name in the FASTA file"), 0, L("O resultado sem o caminho não deixa conferir as escolhas.", "The result without the path doesn't let anyone check the choices."))]),
 ],
}
assert sum(d.get("pontos") or max(o["pontos"] for o in d["opcoes"]) for d in PROJETO["decisoes"]) == 100
