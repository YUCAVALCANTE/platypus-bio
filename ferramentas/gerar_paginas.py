"""Gera as páginas do Platypus.bio a partir do conteúdo: index.html (a casca do jogo), ementa/, aulas/ e 404.html.
As páginas estáticas trazem português e inglês (data-l); js/pagina.js mostra o idioma escolhido. Sem JavaScript, fica o português.
Uso: python3 ferramentas/gerar_paginas.py [--conferir]"""
import html, json, re, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
C = json.loads((RAIZ / "conteudo/jogo.json").read_text(encoding="utf-8"))
S = json.loads((RAIZ / "conteudo/site.json").read_text(encoding="utf-8"))["mundos"]
V = 1  # versão do CSS: suba ao mudar css/
URL = "https://yucavalcante.com/platypus-bio/"
HORAS = 16
CSP = ("default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data: https://*.goatcounter.com; font-src 'self'; "
       "connect-src 'self' https://mssudkzjvzbbdnlwnxso.supabase.co https://*.goatcounter.com; worker-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'")
e = lambda s: html.escape(str(s), quote=False)
def neg(s): return re.sub(r"`(.+?)`", r"<code>\1</code>", re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", e(s))).replace("R$ ", "R$\u00a0")
def rico(s):
    sai, lista = [], []
    for l in s.split("\n") + [""]:
        if l.startswith("- "): lista.append(f"<li>{neg(l[2:])}</li>"); continue
        if lista: sai.append("<ul>" + "".join(lista) + "</ul>"); lista = []
        if l.strip(): sai.append(f"<p>{neg(l)}</p>")
    return "".join(sai)
def duas(tag, pt, en, cls="", f=neg):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c} data-l="pt">{f(pt)}</{tag}><{tag}{c} data-l="en" lang="en" hidden>{f(en)}</{tag}>'
def d(tag, o, cls="", f=neg):
    if isinstance(o, str): return f"<{tag}>{f(o)}</{tag}>"
    return duas(tag, o["pt"], o["en"], cls, f)
vai = lambda pt, en: f'<span data-l="pt">{neg(pt)}</span><span data-l="en" lang="en" hidden>{neg(en)}</span>'
QUEM = {"platypus": ("Platypus", "Platypus"), "equidna": ("Doutora Equidna", "Doctor Echidna"), "tato": ("Tato", "Tato"), "lontra": ("Dona Lontra", "Dona Lontra")}
ATO = [(a["nome"]["pt"], a["nome"]["en"], a["frase"]["pt"], a["frase"]["en"]) for a in C["atos"]]
img = lambda r, nome, w, h, cls="", extra=' loading="lazy"': f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="{r}img/{nome}" alt="" width="{w}" height="{h}"{extra}>'
PROV = {"@type": "Organization", "name": "Code Fauna", "url": "https://yucavalcante.com/code-fauna/"}

def cabeca(r, cam, titulo, desc, ld, tipo="website", jogo=False):
    assert len(titulo) <= 60 and len(desc) <= 155, (titulo, len(titulo), len(desc))
    u = URL + cam
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<title>{e(titulo)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#efecf4">
<link rel="canonical" href="{u}">
<link rel="alternate" hreflang="pt-BR" href="{u}">
<link rel="icon" href="{r}img/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="{r}img/apple-touch-icon.png">
<link rel="manifest" href="{r}manifest.webmanifest">
<meta property="og:type" content="{tipo}">
<meta property="og:site_name" content="Code Fauna">
<meta property="og:title" content="{html.escape(titulo)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{URL}img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="pt_BR">
<meta property="og:locale:alternate" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preload" href="{r}fontes/vollkorn-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}css/base.css?v={V}">
<link rel="stylesheet" href="{r}css/{"jogo" if jogo else "paginas"}.css?v={V}">
{"".join(f'<link rel="preload" href="img/{i}.webp" as="image">' for i in ("logo", "rio", "platypus")) if jogo else ""}{f'<link rel="modulepreload" href="{r}js/jogo/app.js">' if jogo else f'<script src="{r}js/pagina.js" type="module"></script>'}
<script src="/code-fauna/js/medicao.js" defer></script>
</head>
'''
def topo(r, gaveta=1):
    return f'''<body>
<a class="pular" href="#conteudo">{vai("Pular para o conteúdo", "Skip to content")}</a>
<header class="topo"><div class="topo-in">
  <a class="voltar-cf" href="/code-fauna/" aria-label="Code Fauna"><span aria-hidden="true">‹</span><span class="vt">Code Fauna</span></a>
  <a class="marca" href="{r}">Platypus.bio</a>
  <div class="lang" role="group" aria-label="Idioma / Language"><button type="button" data-lang="pt" aria-pressed="true" aria-label="PT, português">PT</button><button type="button" data-lang="en" aria-pressed="false" aria-label="EN, English">EN</button></div>
</div></header>
<main id="conteudo" tabindex="-1" data-gaveta="{gaveta}">
'''
def pe(r):
    return f'''</main>
<footer class="rodape">
  <p>{vai("Platypus.bio faz parte da Code Fauna: jogos educacionais gratuitos e de código aberto, por Yury Cavalcante.", "Platypus.bio is part of Code Fauna: free, open source educational games by Yury Cavalcante.")}</p>
  <p class="links"><a href="{r}">{vai("Jogar", "Play")}</a><a href="{r}ementa/">{vai("Ementa", "Syllabus")}</a><a href="{r}aulas/">{vai("Aulas para ler", "Lessons to read")}</a><a href="/code-fauna/">{vai("Todos os jogos", "All games")}</a><a href="https://github.com/YUCAVALCANTE/platypus-bio">GitHub</a><a href="/code-fauna/privacidade/">{vai("Privacidade", "Privacy")}</a><a href="/code-fauna/termos/">{vai("Termos", "Terms")}</a></p>
</footer>
</body>
</html>
'''
def curso(u):
    return {"@context": "https://schema.org", "@type": "Course", "name": "Platypus.bio · Curso de bioinformática e DNA", "url": u, "image": URL + "img/og.jpg",
      "description": "Bioinformática do zero, com Python e DNA de verdade: tradução, FASTA e FASTQ, qualidade, alinhamento, BLAST, árvores, expressão gênica, variantes, consentimento e análise reproduzível.",
      "inLanguage": ["pt-BR", "en"], "isAccessibleForFree": True, "educationalLevel": "Intermediário", "coursePrerequisites": "Python básico: variáveis, listas e funções. Não precisa saber biologia.",
      "teaches": ["bioinformática", "DNA, RNA e proteína", "FASTA e FASTQ", "alinhamento de sequências", "Needleman-Wunsch e Smith-Waterman", "BLAST", "árvores filogenéticas", "expressão gênica", "classificação de variantes", "Biopython", "privacidade genética"],
      "provider": PROV, "author": {"@type": "Person", "name": "Yury Cavalcante", "url": "https://yucavalcante.com/"},
      "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "courseWorkload": f"PT{HORAS}H"},
      "offers": {"@type": "Offer", "price": 0, "priceCurrency": "BRL", "category": "Free"},
      "syllabusSections": [{"@type": "Syllabus", "name": f"Mundo {m['numero']} · {S[m['numero'] - 1]['nome_pt']}", "description": m["tema"]["pt"]} for m in C["mundos"]]}
NM, NQ = len(C["mundos"]), len(C["ordem"])
saida = {}
# ---------- o jogo
lista = "\n".join(f'      <li><a href="aulas/{m["numero"]:02d}/">{e(S[m["numero"] - 1]["nome_pt"])}: {e(m["tema"]["pt"])}</a> ' + "; ".join(e(C["missoes"][i]["titulo"]["pt"]) for i in m["missoes"]) + "</li>" for m in C["mundos"])
saida["index.html"] = cabeca("", "", "Curso de bioinformática grátis · Platypus.bio", "Aprenda bioinformática jogando: DNA, FASTA, alinhamento, BLAST, árvores e variantes, com Python no navegador. Grátis, em português e inglês.", curso(URL), jogo=True) + f'''<body>
<a class="pular" href="#app">Pular para o conteúdo / Skip to content</a>
<header id="topo" class="topo"></header>
<main id="app" tabindex="-1">
  <div class="carregando">
    <h1>Platypus.bio: curso gratuito de bioinformática e DNA</h1>
    <p>O DNA é um texto de quatro letras, e a bioinformática usa programas para ler esse texto. Com o Platypus, um ornitorrinco que cuida de um museu de lâminas, você aprende a traduzir, alinhar e comparar sequências de verdade, e a dizer só o que os dados sustentam. São {NM} mundos, {NQ} missões, um projeto final e certificado gratuito, em português e inglês, sem instalar nada.</p>
    <p>Abrindo as gavetas…</p>
    <ol>
{lista}
    </ol>
    <p><a href="ementa/">Ver a ementa completa</a></p>
  </div>
</main>
<noscript><p class="carregando">O jogo precisa de JavaScript. As <a href="aulas/">aulas para ler</a> funcionam sem ele.</p></noscript>
<script type="module" src="js/jogo/app.js"></script>
</body>
</html>
'''
# ---------- a ementa: o armário, com as doze lâminas coradas
def trecho(m):
    n = m["numero"]; w = S[n - 1]
    itens = "".join(f"<li>{d('span', C['missoes'][i]['titulo'])}</li>" for i in m["missoes"])
    return f'''<li class="trecho-em" id="mundo-{n}">
  <div class="te-arte">{img("../", f"cena-{n:02d}-pronto.webp", 620, 446)}</div>
  <article><h3>{vai(f"{n:02d}. " + w["nome_pt"], f"{n:02d}. " + w["nome"])}</h3>
    {duas("p", m["tema"]["pt"], m["tema"]["en"], "te-tema")}
    <ul class="te-missoes">{itens}</ul>
    <p class="te-sabe"><b>{vai("Você sai sabendo", "You'll be able to")}</b> {d("span", m["sabe"])}</p>
    <a class="te-aula" href="../aulas/{n:02d}/">{vai(f"Ler a aula de {w['nome_pt']}", f"Read the {w['nome']} lesson")}</a>
  </article></li>'''
partes = ""
for a in range(1, len(ATO) + 1):
    ms = [m for m in C["mundos"] if m["ato"] == a]; x = ATO[a - 1]
    partes += f'<section class="parte" data-gaveta="{a}" aria-labelledby="parte-{a}"><h2 id="parte-{a}">{vai(f"Gaveta {a}", f"Drawer {a}")} <b>{vai(x[0], x[1])}</b></h2>{duas("p", x[2], x[3], "parte-frase")}<ol start="{ms[0]["numero"]}">{"".join(trecho(m) for m in ms)}</ol></section>'
gente = [("platypus", 760, 543, "Platypus", "Platypus", "Ornitorrinco e curador das lâminas. É parente de todo mundo e difícil de classificar, por isso desconfia de etiqueta apressada.", "A platypus and keeper of the slides. Related to everyone and hard to classify, he's wary of hasty labels."),
 ("equidna", 760, 691, "Doutora Equidna", "Doctor Echidna", "Quer saber de onde veio a amostra, quem mediu e o que ficou de fora. Só então olha o resultado.", "She wants to know where the sample came from, who measured it and what was left out. Only then does she look at the result."),
 ("tato", 760, 518, "Tato", "Tato", "Girino com pressa. Faz as perguntas que todo mundo tem vergonha de fazer e aprende vendo o que deu errado.", "A tadpole in a hurry. He asks the questions everyone is too shy to ask and learns from what went wrong."),
 ("lontra", 607, 760, "Dona Lontra", "Dona Lontra", "Fala por quem doou amostra. Pergunta para que serve, quem vai ver e como se faz para sair.", "She speaks for those who donated samples. She asks what it's for, who will see it and how to leave.")]
cast = "".join(f'<li>{img("../", f"{g[0]}.webp", g[1], g[2])}<div><h3>{vai(g[3], g[4])}</h3>{duas("p", g[5], g[6])}</div></li>' for g in gente)
perg = [("Preciso saber biologia?", "Do I need to know biology?", "Não. O jogo começa nas quatro letras do DNA e explica cada palavra nova quando ela aparece.", "No. The game starts with the four letters of DNA and explains each new word as it comes up."),
 ("Preciso saber programar?", "Do I need to know how to program?", "Um pouco de Python: variáveis, listas e funções. Os três primeiros mundos quase não pedem código. Se ainda não tem, comece pelo Coral.py, também gratuito.", "A little Python: variables, lists and functions. The first three worlds need almost no code. If you're not there yet, start with Coral.py, also free."),
 ("Posso analisar o meu próprio DNA?", "Can I analyse my own DNA?", "Não aqui. O jogo não recebe DNA de pessoas, não interpreta exames e não dá diagnóstico. As sequências são de bichos, e as variantes humanas são inventadas. Para um exame seu, procure um profissional de genética médica ou de aconselhamento genético.", "Not here. The game takes no human DNA, interprets no tests and gives no diagnosis. The sequences come from animals, and the human variants are made up. For your own test, see a medical genetics professional or a genetic counsellor."),
 ("Preciso instalar ou pagar alguma coisa?", "Do I have to install or pay for anything?", "Não. O Python roda no navegador e as sequências já vêm com o jogo. Nada do que você escreve sai do aparelho.", "No. Python runs in your browser and the sequences come with the game. Nothing you write leaves your device."),
 ("Tem certificado?", "Is there a certificate?", f"Tem, gratuito, de {HORAS} horas, depois das {NQ} missões e do projeto final. É de conclusão de curso livre, e com a conta opcional ganha um código de verificação.", f"Yes, a free {HORAS}-hour one, after the {NQ} missions and the final project. It certifies completion of an open course, and with the optional account it gets a verification code.")]
bruto = lambda s: s
LINHAS = [("a", "Os ornitorrincos e as equidnas, que também põem ovos.", "Platypuses and echidnas, which also lay eggs.", "Boa pergunta para começar, mas a equidna fica do lado do ornitorrinco. Os dois juntos são os monotremados, e a questão é quem é parente do par.", "A good place to start, but the echidna sits next to the platypus. The two together are the monotremes, and the question is who is related to the pair."),
 ("b", "As aves e os répteis, por causa dos ovos e do bico.", "Birds and reptiles, because of the eggs and the bill.", "O ovo é herança antiga, e o bico dele nem é igual ao de um pato. Característica guardada não aproxima parentes: o que conta é o ancestral mais recente em comum.", "The egg is an old inheritance, and its bill isn't even like a duck's. A trait kept from the past doesn't make relatives closer: what counts is the most recent common ancestor."),
 ("c", "Os outros mamíferos: cangurus, gente e bois, todos à mesma distância.", "The other mammals: kangaroos, people and cows, all equally distant.", "É isso! Cangurus, gente e bois têm um ancestral comum que não é ancestral do ornitorrinco. Por isso ele é tão parente seu quanto de um canguru. No mundo 8 você monta essa árvore com DNA.", "That's it! Kangaroos, people and cows share an ancestor that isn't the platypus's. So it's as closely related to you as to a kangaroo. In world 8 you build this tree from DNA.")]
linhas = "".join(f'<label><input type="radio" name="linha" value="{v}">{vai(p, i)}</label>' for v, p, i, _, _ in LINHAS)
porques = "".join(f'<p data-porque="{v}" data-l="pt" hidden>{neg(p)}</p><p data-porque="{v}" data-l="en" lang="en" hidden>{neg(i)}</p>' for v, _, _, p, i in LINHAS)
saida["ementa/index.html"] = cabeca("../", "ementa/", "Ementa: bioinformática e DNA · Platypus.bio", "Os 12 mundos do Platypus.bio: DNA, FASTA, qualidade, alinhamento, BLAST, árvores, expressão gênica, variantes, consentimento e projeto.", curso(URL + "ementa/")) + topo("../") + f'''<section class="capa">
  <img class="capa-rio" src="../img/rio.webp" alt="" width="1920" height="620">
  <div class="capa-tx">
    <h1>{img("../", "logo.webp", 1232, 260, "capa-logo", "")}<span class="visualmente-oculto">Platypus.bio: </span><span class="capa-h1">{vai("Bioinformática e DNA, do zero", "Bioinformatics and DNA, from scratch")}</span></h1>
    {duas("p", "Leia. Alinhe. Questione.", "Read it. Align it. Question it.", "slogan")}
    {duas("p", "O DNA é um texto de quatro letras. Em 12 mundos, você completa fitas à mão, escreve Python que lê FASTA, alinha genes de bichos de verdade, acha o dono de uma sequência sem nome e aprende a dizer só o que a evidência sustenta.", "DNA is a text in four letters. Across 12 worlds, you complete strands by hand, write Python that reads FASTA, align genes from real animals, find the owner of an unnamed sequence and learn to say only what the evidence supports.", "lead")}
    <p class="acoes"><a class="btn tinta grande" href="../">{vai("Começar a jogar", "Start playing")}</a><a class="btn vazado" href="#armario">{vai("Ver os 12 mundos", "See the 12 worlds")}</a></p>
    <ul class="fatos"><li><b>{NQ}</b> {vai("missões", "missions")}</li><li><b>{HORAS} h</b> {vai("de curso", "of course")}</li><li><b>PT · EN</b> {vai("nos dois idiomas", "in both languages")}</li><li><b>R$ 0</b> {vai("com certificado", "certificate included")}</li></ul>
  </div>
  {img("../", "platypus-explica.webp", 760, 543, "capa-bicho", "")}
</section>
<section class="papel prova" aria-labelledby="prova-t">
  <h2 id="prova-t">{vai("Experimente: de quem o ornitorrinco é parente?", "Try it: who is the platypus related to?")}</h2>
  {duas("p", "Ele tem bico, põe ovos e dá leite. Fora a equidna, que é do mesmo grupo, quem são os parentes mais próximos do ornitorrinco?", "It has a bill, lays eggs and makes milk. Apart from the echidna, which is in the same group, who are the platypus's closest relatives?")}
  <div data-prova><fieldset class="linhas"><legend class="visualmente-oculto">{vai("Escolha os parentes", "Choose the relatives")}</legend>{linhas}</fieldset><div class="porques" aria-live="polite">{duas("p", "Toque em uma resposta para ver o porquê.", "Tap an answer to see why.", "toque")}{porques}</div></div>
</section>
<div id="armario" class="armario">{partes}</div>
<section class="papel projeto-em"><div>
  <p class="kicker">{vai("Projeto final", "Final project")}</p><h2>{d("span", C["projeto"]["titulo"])}</h2>
  {duas("p", "Uma lâmina sem nome no fundo do armário e dez passos sem dica: organizar o dado cru, ler a pilha de leituras, escrever o Python, procurar no arquivo, montar a árvore e revisar a etiqueta que vai para a vitrine.", "An unnamed slide at the back of the cabinet and ten steps with no hints: organise the raw data, read the pileup, write the Python, search the archive, build the tree and review the label that goes in the display case.")}
  {duas("p", "Com **75 pontos** e os quatro passos essenciais certos, o certificado é seu.", "With **75 points** and the four essential steps right, the certificate is yours.")}</div>
  {img("../", "selos/projeto.webp", 240, 240)}
</section>
<section class="turma" aria-labelledby="turma-t"><h2 id="turma-t">{vai("Quem trabalha no museu com você", "Who works in the museum with you")}</h2><ul>{cast}</ul></section>
<section class="papel perguntas"><h2>{vai("Perguntas antes de começar", "Questions before you start")}</h2>{"".join(f"<details><summary>{vai(q[0], q[1])}</summary>{duas('p', q[2], q[3], f=bruto)}</details>" for q in perg)}
  <p class="acoes"><a class="btn tinta grande" href="../">{vai("Começar pelo mundo 1", "Start with world 1")}</a></p></section>
''' + pe("../")

# ---------- aulas para ler
def pergunta(x):
    """A pergunta de revisão da missão, com as três respostas e a explicação fechada."""
    q = x["revisao"][0]
    return f'''<div class="aula-pergunta"><p class="ap-q">{d("span", q["enunciado"])}</p><ol type="A">{"".join(f"<li>{d('span', o['texto'])}</li>" for o in q["opcoes"])}</ol><details><summary>{vai("Pense antes de abrir a resposta", "Think before opening the answer")}</summary>{"".join(f"<p><strong>{'ABC'[k]}.</strong> {d('span', o['texto'])}</p>" for k, o in enumerate(q["opcoes"]) if o.get("certa"))}{d("div", q["explica"], "", rico)}</details></div>'''
def aula(m):
    n = m["numero"]; w = S[n - 1]; nome = w["nome_pt"]; corpo = ""
    for k, i in enumerate(m["missoes"], 1):
        x = C["missoes"][i]; q = x["quem"]
        termos = "".join(f'<dt>{d("span", t["t"])}</dt><dd>{d("span", t["d"])}</dd>' for t in x["termos"])
        corpo += f'''<section class="papel aula-parte" id="{i}">
  <p class="kicker">{vai(f"Parte {k} de {len(m['missoes'])}", f"Part {k} of {len(m['missoes'])}")}</p><h2>{d("span", x["titulo"])}</h2>
  <div class="fala"><img class="fala-ret" src="../../img/retrato-{q}.webp" alt="" width="200" height="200" loading="lazy"><div class="fala-papel"><p class="fala-quem">{vai(*QUEM[q])}</p>{d("div", x["abertura"], "", rico)}</div></div>
  {d("div", x["ideia"], "aula-ideia", rico)}
  {pergunta(x)}
  <div class="aula-termos"><h3>{vai("Palavras novas", "New words")}</h3><dl>{termos}</dl></div>
  <p class="aula-regra"><b>{vai("Para o caderno", "For the notebook")}</b> {d("span", x["regra"])}</p>
  <p><a class="btn vazado mini" href="../../#/missao/{i}">{vai("Praticar no jogo", "Practise in the game")}</a></p>
</section>'''
    ant = f'<a class="btn vazado" href="../{n-1:02d}/">{vai("‹ " + S[n-2]["nome_pt"], "‹ " + S[n-2]["nome"])}</a>' if n > 1 else ""
    prox = f'<a class="btn tinta" href="../{n+1:02d}/">{vai(S[n]["nome_pt"] + " ›", S[n]["nome"] + " ›")}</a>' if n < NM else f'<a class="btn tinta" href="../../">{vai("Começar a jogar", "Start playing")}</a>'
    u = f"aulas/{n:02d}/"
    ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": f"{nome}: {m['tema']['pt']}", "url": URL + u, "inLanguage": ["pt-BR", "en"], "isAccessibleForFree": True, "learningResourceType": "Aula", "teaches": m["tema"]["pt"], "image": URL + "img/og.jpg",
          "isPartOf": {"@type": "Course", "name": "Platypus.bio · Curso de bioinformática e DNA", "url": URL, "description": "Curso gratuito de bioinformática e DNA.", "provider": PROV}, "provider": PROV}
    tit = f"{nome}: {m['tema']['pt'].rstrip('.')} · Platypus.bio"
    if len(tit) > 60: tit = f"{nome} · Bioinformática e DNA · Platypus.bio"
    desc = f"Aula grátis, {n} de 12: bioinformática e DNA. " + w["missao"]["pt"].replace("**", "")
    saida[u + "index.html"] = cabeca("../../", u, tit, desc[:155], ld, "article") + topo("../../", m["ato"]) + f'''<div class="pagina larga">
  <a class="voltar" href="../">{vai("‹ Todas as aulas", "‹ All lessons")}</a>
  <header class="aula-capa papel"><div><p class="kicker">{vai(f"Aula {n} de {NM}", f"Lesson {n} of {NM}")}</p><h1>{vai(nome, w["nome"])}</h1>{duas("p", m["tema"]["pt"], m["tema"]["en"], "lead")}{d("p", w["missao"])}</div>{img("../../", f"cena-{n:02d}-pronto.webp", 620, 446, "", "")}</header>
{corpo}
  <p class="acoes aula-nav">{ant}{prox}</p>
</div>''' + pe("../../")
for m in C["mundos"]: aula(m)
indice = "".join(f'<li><a href="{m["numero"]:02d}/">{img("../", f"cena-{m['numero']:02d}-pronto.webp", 620, 446)}<b>{m["numero"]}. {vai(S[m["numero"]-1]["nome_pt"], S[m["numero"]-1]["nome"])}</b>{duas("small", m["tema"]["pt"], m["tema"]["en"])}</a></li>' for m in C["mundos"])
saida["aulas/index.html"] = cabeca("../", "aulas/", "Aulas para ler: bioinformática · Platypus.bio", "As 12 aulas do Platypus.bio em texto: DNA, proteína, FASTA, qualidade, alinhamento, BLAST, árvores, expressão, variantes e consentimento.",
    {"@context": "https://schema.org", "@type": "ItemList", "name": "Aulas do Platypus.bio", "itemListElement": [{"@type": "ListItem", "position": m["numero"], "name": S[m["numero"]-1]["nome_pt"], "url": f"{URL}aulas/{m['numero']:02d}/"} for m in C["mundos"]]}) + topo("../") + f'''<div class="pagina larga"><header class="papel"><h1>{vai("O caderno de laboratório", "The lab notebook")}</h1>{duas("p", "As mesmas lições do jogo, para ler com calma ou imprimir. A prática, com as fitas, as lentes e o Python, fica no jogo.", "The same lessons as the game, to read at your own pace or print. The practice, with the strands, the lenses and Python, is in the game.", "lead")}<p class="acoes"><a class="btn tinta" href="../">{vai("Começar a jogar", "Start playing")}</a><a class="btn vazado" href="../ementa/">{vai("Ver a ementa", "See the syllabus")}</a></p></header>
<ol class="indice">{indice}</ol></div>''' + pe("../")
# ---------- 404 (caminhos absolutos: ela aparece em qualquer endereço)
B = "/platypus-bio/"
saida["404.html"] = cabeca(B, "404.html", "Página não encontrada · Platypus.bio", "Esta página não existe.", {"@context": "https://schema.org", "@type": "WebPage", "name": "404"}).replace('<link rel="canonical" href="' + URL + '404.html">', '<meta name="robots" content="noindex">') + topo(B) + f'''<div class="pagina"><section class="papel perdida">{img(B, "platypus-preocupa.webp", 760, 543, "", "")}<div><p class="kicker">404</p><h1>{vai("Esta lâmina não está no armário", "This slide isn't in the cabinet")}</h1>{duas("p", "O endereço pode ter uma letra trocada. O Platypus já olhou nas quatro gavetas.", "The address may have one letter swapped. Platypus has checked all four drawers.")}<p class="acoes"><a class="btn tinta" href="{B}">{vai("Voltar ao armário", "Back to the cabinet")}</a><a class="btn vazado" href="{B}aulas/">{vai("Ver as aulas", "See the lessons")}</a></p></div></section></div>''' + pe(B)

errado = []
for cam, txt in saida.items():
    f = RAIZ / cam
    if "--conferir" in sys.argv:
        if not f.exists() or f.read_text(encoding="utf-8") != txt: errado.append(cam)
    else:
        f.parent.mkdir(parents=True, exist_ok=True); f.write_text(txt, encoding="utf-8")
if errado: sys.exit("fora de dia (rode python3 ferramentas/gerar_paginas.py): " + ", ".join(errado))
print(f"{len(saida)} páginas " + ("em dia" if "--conferir" in sys.argv else "geradas"))
