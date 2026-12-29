"""Platypus.bio: peças para escrever o conteúdo das missões em Python (PT e EN lado a lado).
Os arquivos ato1.py … ato4.py usam estas funções; gerar_conteudo.py junta tudo em conteudo/jogo.json.

O código das missões é escrito uma vez, com nomes em português, dentro de cod(...). A versão em inglês sai do
glossário abaixo, palavra por palavra (menor_grupo vira smallest_group). Comentários e frases vão entre «português|inglês».
ferramentas/conferir_codigo.py roda os dois idiomas."""
import keyword, re, builtins

GLOSS = dict(x.split("=") for x in """
sequencia=sequence sequencias=sequences letra=letter letras=letters fita=strand par=pair pares=pairs complemento=complement reverso=reverse volta=back ida=forward contar=count_letters contagem=count contagens=counts total=total_sum soma=total_sum
trinca=codon trincas=codons proteina=protein proteinas=proteins aminoacido=amino_acid tabela=table codigo=code inicio=start fim=end parada=stop paradas=stops quadro=frame quadros=frames traduzir=translate primeira=first ultima=last achar=find_in
nome=name nomes=names registro=record registros=records linha=line linhas=lines arquivo=file texto=text ler=read_in abrir=open_file bloco=block qualidade=quality qualidades=qualities erro=error erros=errors leitura=read leituras=reads chance=chance media=mean limite=cutoff minimo=minimum
posicao=position posicoes=positions referencia=reference mudanca=change mudancas=changes base=base bases=bases apoio=support votos=votes copia=copy copias=copies unicas=unique_ones unica=unique vista=seen vistas=seen chave=key
amostra=sample amostras=samples tubo=tube tubos=tubes planilha=sheet faltam=missing sobram=extra coleta=collected lugar=place especie=species especies=species_list data=date
acerto=match troca=mismatch buraco=gap buracos=gaps pontos=score melhor=best matriz=matrix coluna=column cima=up lado=left diagonal=diagonal iguais=same diferentes=different diferenca=difference diferencas=differences distancia=distance distancias=distances identidade=identity comprimento=length tamanho=size
palavra=word palavras=words indice=index esperado=expected achados=hits achado=hit banco=database consulta=query fragmento=fragment resultado=result resultados=results
gene=gene genes=genes valor=value valores=values grupo=group grupos=groups frio=cold quente=warm ordem=order lugares=ranks corte=cut milhao=million lote=batch lotes=batches corrigir=adjust corrigido=adjusted menor=smallest maior=largest
frequencia=frequency frequencias=frequencies variante=variant variantes=variants vezes=times pessoas=people pessoa=person populacao=population comum=common rara=rare raras=rare
idade=age cidade=town faixa=band participante=participant participantes=participants colunas=columns menor_grupo=smallest_group sozinhos=alone consentimento=consent uso=use usos=uses finalidade=purpose pedido=request publicar=publish remover=remove retirados=withdrawn
versao=version versoes=versions passo=step passos=steps semente=seed relatorio=report saida=output resumo=summary entrada=input
de=of da=of do=of em=in no=in na=in por=per com=with sem=without e=and ou=or a=a um=one dois=two tres=three zero=zero novo=new nova=new novas=new novos=new cada=each todas=all_of todos=all_of outro=other vazio=empty vazia=empty igual=equal
quantos=how_many quantas=how_many atual=current seguinte=next antes=before depois=after conta=tally feito=done certo=right parte=part partes=parts curta=short longa=long meio=middle
alunos=students efeito=effect tato=tato fora=outside orf=orf metade=half comparar=compare conteudo=content traducao=translation minusculas=lowercase segundo=second gc=gc simbolo=symbol conferir=check_all phred=phred misto=mixed arquivos=files needleman=needleman wunsch=wunsch museu=museum conferencia=checking peso=weight vazias=blank_lines nota=score_value melhor_nota=best_score recortar=cut_out seis=six diferente=differ recorte=cutout esperados=expected dez=ten acaso=chance start=start setdefault=setdefault bh=bh cpm=cpm rampa=ramp nada=nothing folga=slack morna=warm notas=ranking cinco=five cabe=fits segunda=monday sexta=friday empate=tie presos=stuck panga=panga tropeco=stumble fdr=fdr fichario=word_index fria=cold livres=free longe=far claro=clear descobertas=discoveries estica=stretches identificar=identify linguado=flounder bocourti=bocourti ultimo=last_one tudo=everything menos=fewer objetivo=purpose qmin=qmin olhar=check olhar_grupos=check_groups ficha=analysis_card limites=limits item=item etiqueta=label parametros=parameters nota_para_o_jornal=press_note uf=state pronta=ready python=python poucos=too_few olhadas=examined permissao=permission dados=dataset nenhum=none_at_all ok=ok obrigatorios=required pequeno=small anonimidade=anonymity contato=contact biopython=biopython gente=people entrega=delivery o_que_falta=whats_missing filtrar=filter_reads filtro=filter ficam=kept animal=animal fitas=strands uma=one ornitorrinco=platypus equidna=echidna peixe=fish peixes=fish humano=human canguru=kangaroo galinha=chicken padrao=standard mitocondria=mitochondria rna=rna dna=dna
""".split())
# palavras que já valem nos dois idiomas
IGUAIS = set("Ornithorhynchus anatinus Tachyglossus aculeatus cox NC L nATG nTTC nTTT nCCC nGGG".split()) | set(keyword.kwlist) | set(dir(builtins)) | set("""True False self test tests py json csv tsv md os re append sort key reverse lower upper strip split splitlines join items keys values get copy pop insert remove extend update add index count find startswith endswith replace translate maketrans isupper lines fasta fastq fa fq gff bed vcf bam sam txt
Counter collections defaultdict math log2 log10 log sqrt exp Bio Seq SeqIO SeqRecord Align PairwiseAligner StringIO io parse reverse_complement transcribe to_stop table seq id description letter_annotations phred_quality score align mode global local match_score mismatch_score open_gap_score extend_gap_score gap_score aligner
q x y z i j k n m d r s v p b c w u t g f ef A C G T U ATG TAA TAG TGA GC Q AF AC AN CPM TPM BH pH ctrl hashlib sha256 hexdigest encode hash datetime sys random seed main ACGT TACG statistics mean isclose abs_tol round enumerate zip sorted range len""".split())
_ID = re.compile(r"[A-Za-zÀ-ÿ_][A-Za-zÀ-ÿ_0-9]*")
FALTAM = set()

def _palavra(w):

    if w in GLOSS: return GLOSS[w]
    if w.lower() in GLOSS: g = GLOSS[w.lower()]; return g.upper() if w.isupper() and len(w) > 1 else g[0].upper() + g[1:] if w[0].isupper() else g
    return None

def _nome(m, avisa=True):
    w = m.group(0)
    if w in IGUAIS or re.fullmatch("[ACDEFGHIKLMNPQRSTVWYg]+[ACDEFGHIKLMNPQRSTVWYt]", w) and len(w) > 1: return w
    t = _palavra(w)
    if t: return t
    sai = []
    for p in re.split(r"(_|\d+)", w):
        if not p or p == "_" or p.isdigit(): sai.append(p); continue
        t = _palavra(p) if p not in ("test",) else p
        if t is None:
            if avisa and p not in IGUAIS and p.lower() not in IGUAIS: FALTAM.add(p)
            t = p
        sai.append(t)
    return "".join(sai)

def traduz(src, avisa=True):
    """Só o código; o que está em «pt|en» já vem escrito nos dois idiomas."""
    partes = re.split(r"(«[^»]*»)", src)
    return "".join(p[1:-1].split("|")[1] if p.startswith("«") else _ID.sub(lambda m: _nome(m, avisa), p) for p in partes)

def cod(src):
    if isinstance(src, dict): return src
    src = src.strip("\n")
    return {"pt": re.sub(r"«([^|»]*)\|[^»]*»", r"\1", src), "en": traduz(src)}

def L(pt, en):
    """Texto nos dois idiomas. Dentro de `crases`, o código pode ficar em português nos dois: o inglês é traduzido pelo glossário."""
    return {"pt": pt, "en": re.sub(r"`([^`]+)`", lambda m: "`" + traduz(m.group(1), False) + "`", en)}

# ---------- contextos ----------
def codigo(arquivo, src): return {"tipo": "codigo", "arquivo": cod(arquivo), "codigo": cod(src)}
def saida(pt, en=None, titulo=None): return {"tipo": "saida", "texto": L(pt, en) if en else cod(pt), **({"titulo": titulo} if titulo else {})}
def tabela(colunas, linhas, legenda=None): return {"tipo": "tabela", "colunas": colunas, "linhas": linhas, **({"legenda": legenda} if legenda else {})}
def nota(texto, titulo=None): return {"tipo": "nota", "texto": texto, **({"titulo": titulo} if titulo else {})}

# ---------- exercícios ----------
def _base(tipo, enunciado, explica, pistas, contexto=None, **extra):
    assert len(pistas) == 2, enunciado
    d = {"tipo": tipo, "enunciado": enunciado, "explica": explica, "pistas": pistas}
    if contexto: d["contexto"] = contexto if isinstance(contexto, list) else [contexto]
    d.update({k: v for k, v in extra.items() if v is not None})
    return d

_giro = [0]

def _girar(opcoes):
    """Põe a certa numa posição que gira (A, B, C, A...), mantendo a ordem das erradas.
    Sem isso, quem escreve tende a pôr a certa sempre no começo."""
    certa = next(o for o in opcoes if o[1])
    erradas = [o for o in opcoes if not o[1]]
    alvo = _giro[0] % len(opcoes)
    _giro[0] += 1
    return erradas[:alvo] + [certa] + erradas[alvo:]

def escolha(enunciado, opcoes, explica, pistas, contexto=None, apoio=None):
    """opcoes = [(texto, certa, porque)]: exatamente uma certa; o porquê aparece quando a pessoa escolhe aquela ficha."""
    assert sum(1 for o in opcoes if o[1]) == 1, enunciado
    opcoes = _girar(opcoes)
    return _base("escolha", enunciado, explica, pistas, contexto, apoio=apoio,
                 opcoes=[{"texto": t, "certa": c, "porque": p} for t, c, p in opcoes])

def multipla(enunciado, opcoes, explica, pistas, contexto=None, apoio=None):
    opcoes = [(o[0], o[1]) for o in opcoes]
    """opcoes = [(texto, certa)]"""
    assert any(c for _, c in opcoes) and not all(c for _, c in opcoes), enunciado
    return _base("multipla", enunciado, explica, pistas, contexto, apoio=apoio, opcoes=[{"texto": t, "certa": c} for t, c in opcoes])

def classificar(enunciado, categorias, itens, explica, pistas, contexto=None, apoio=None):
    """categorias = [(id, nome)]; itens = [(texto, id)]"""
    ids = {c[0] for c in categorias}
    assert all(i[1] in ids for i in itens), enunciado
    return _base("classificar", enunciado, explica, pistas, contexto, apoio=apoio,
                 categorias=[{"id": i, "nome": n} for i, n in categorias], itens=[{"texto": t, "cat": c} for t, c in itens])

def ordenar(enunciado, itens, explica, pistas, contexto=None, apoio=None):
    """itens já na ordem certa; o jogo embaralha"""
    return _base("ordenar", enunciado, explica, pistas, contexto, apoio=apoio, itens=itens)

def numero(enunciado, resposta, explica, pistas, contexto=None, unidade=None, tolerancia=0.05, rotulo=None, dica_erro=None, apoio=None):
    return _base("numero", enunciado, explica, pistas, contexto, apoio=apoio, resposta=resposta, unidade=unidade, tolerancia=tolerancia,
                 rotulo=rotulo, dicaErro=dica_erro)


def cacar(enunciado, arquivo, src, alvos, explica, pistas, porques=None, contexto=None):
    """Marcar linhas do código. alvos = trechos (em português) que identificam cada linha certa; porques = {trecho: por que não é essa}."""
    c = cod(src); pt, en = c["pt"].split("\n"), c["en"].split("\n"); assert len(pt) == len(en)
    def onde(t):
        q = [i for i, l in enumerate(pt) if t in l]; assert len(q) == 1, (t, q); return q[0]
    return _base("cacar", enunciado, explica, pistas, contexto, arquivo=cod(arquivo), linhas=[a if a == b else {"pt": a, "en": b} for a, b in zip(pt, en)], alvos=sorted(onde(a) for a in alvos),
                 porques={str(onde(k)): v for k, v in (porques or {}).items()} or None)

# ---------- os exercícios próprios do jogo (js/jogo/laminas.js) ----------
def fita(enunciado, seq, explica, pistas, modo="complemento", dadas=None, teclas=None, tabela=None, contexto=None, apoio=None):
    """modo: complemento, reverso, rna ou proteina. A resposta sai da própria sequência."""
    assert set(seq) <= set("ACGT") and (modo != "proteina" or teclas)
    return _base("fita", enunciado, explica, pistas, contexto, apoio=apoio, seq=seq, modo=modo, dadas=dadas, teclas=teclas, tabela=tabela)
def lente(enunciado, seq, pedido, meta, solucao, explica, pistas, ops=None, max=None, tabela=None, porques=None, organismo=None, bicho=None, alvo=None, contexto=None):
    """meta: silenciosa, troca, parada, quadro, tamanho ou varias."""
    return _base("lente", enunciado, explica, pistas, contexto, seq=seq, pedido=pedido, meta=meta, solucao=solucao, ops=ops, max=max, tabela=tabela, porques=porques, organismo=organismo, bicho=bicho, alvo=alvo)
def empilha(ref, blocos, semente=1):
    """Monta as leituras. blocos = [{ini, fim, n, tam ou passa: posições que toda leitura cobre (começo, fim e fita nunca se repetem), q:(menor, maior), muda:{pos: {alt, n, q, fita: 'ida'|'volta'|None, copias: bool}}}]; a mudança pedida aparece no número exato de leituras."""
    import random; r = random.Random(semente); L_ = []
    for b in blocos:
        larg = b["fim"] - b["ini"]; tam = b.get("tam", larg); n = b["n"]; linhas = []
        if b.get("passa"):  # leituras independentes: nenhuma igual a outra, senão pareceriam cópias
            u, v = min(b["passa"]), max(b["passa"]); jeitos = [(i, f) for i in range(b["ini"], u + 1) for f in range(v + 1, b["fim"] + 1) if 7 <= f - i <= 11]; idas = r.sample(jeitos, (n + 1) // 2); voltas = r.sample(jeitos, n // 2)
            for k in range(n):
                i, f = (voltas if k % 2 else idas)[k // 2]; linhas.append({"i": i, "s": ref[i:f], "q": [r.randint(*b.get("q", (32, 38))) for _ in range(f - i)], "r": k % 2})
        for k in range(0 if b.get("passa") else n):
            i = b["ini"] + (r.randint(0, larg - tam) if tam < larg else 0); linhas.append({"i": i, "s": ref[i:i + tam], "q": [r.randint(*b.get("q", (32, 38))) for _ in range(tam)], "r": k % 2})
        for pos, m in b.get("muda", {}).items():
            cobre = [l for l in linhas if l["i"] <= pos < l["i"] + len(l["s"]) and (not m.get("fita") or l["r"] == (m["fita"] == "volta"))]; assert len(cobre) >= m["n"], (pos, len(cobre)); quem = cobre[:m["n"]] if m.get("copias") else r.sample(cobre, m["n"])
            for z, l in enumerate(quem):
                if m.get("copias"): b0 = quem[0]; l.update(i=b0["i"], r=b0["r"], s=b0["s"], q=list(b0["q"])); l.update({"c": 1} if z else {})
                j = pos - l["i"]; l["s"] = l["s"][:j] + m["alt"] + l["s"][j + 1:]; l["q"][j] = r.randint(*m["q"])
        L_ += sorted(linhas, key=lambda l: (l["i"], l["r"]))
    return [{k: v for k, v in l.items() if v or k in ("i", "s", "q")} for l in L_]
def pilha(enunciado, ref, leituras, posicoes, explica, pistas, contexto=None, apoio=None):
    """posicoes = [(posição contando do zero, 'ref'|'var'|'nada', porquê de quem erra)]"""
    return _base("pilha", enunciado, explica, pistas, contexto, apoio=apoio, ref=ref, leituras=leituras, posicoes=[{"p": p, "r": r, "porque": q} for p, r, q in posicoes])
def nw(a, b, ac=1, tr=-1, bu=-2):
    H = [[j * bu for j in range(len(b) + 1)]] + [[i * bu] + [0] * len(b) for i in range(1, len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1): H[i][j] = max(H[i-1][j-1] + (ac if a[i-1] == b[j-1] else tr), H[i-1][j] + bu, H[i][j-1] + bu)
    return H
def alinhar(enunciado, a, b, solucao, explica, pistas, nomes=None, acerto=1, troca=-1, buraco=-2, contexto=None):
    """A meta é a melhor nota possível, achada por programação dinâmica."""
    meta = nw(a, b, acerto, troca, buraco)[-1][-1]; p = sum(buraco if "-" in (x, y) else acerto if x == y else troca for x, y in zip(*solucao))
    assert p == meta and [x.replace("-", "") for x in solucao] == [a, b], (enunciado, p, meta)
    return _base("alinhar", enunciado, explica, pistas, contexto, a=a, b=b, meta=meta, solucao=list(solucao), nomes=nomes, acerto=acerto, troca=troca, buraco=buraco)
def arvore(enunciado, arv, nomes, alvo, explica, pistas, girar=None, contexto=None):
    return _base("arvore", enunciado, explica, pistas, contexto, arvore=arv, nomes=nomes, alvo=alvo, girar=girar)

def op(v, pt, en=None): return {"v": v, "t": L(pt, en or pt)}
def param(id, rot, ops, ini=None, nota=None, curto=None):
    d = {"id": id, "rot": rot, "ops": ops}
    if ini is not None: d["ini"] = ini
    if nota: d["nota"] = nota
    if curto: d["curto"] = curto
    return d
def meta(texto, m, op, x, porque=None): return {"t": texto, "m": m, "op": op, "x": x, **({"porque": porque} if porque else {})}
def prever(q, ops, certa, fim): return {"q": q, "ops": ops, "certa": certa, "fim": fim}
def bancada(enunciado, lab, campos, colunas, solucao, explica, pistas, metas=None, cobrir=None, cobrirTx=None, prever=None, graf=None, fixos=None, contexto=None):
    """solucao = lista de configurações para rodar, na ordem; a última precisa cumprir todas as metas."""
    assert metas or cobrir; assert not cobrir or cobrirTx
    return _base("bancada", enunciado, explica, pistas, contexto, lab=lab, campos=campos, colunas=colunas, solucao=solucao, metas=metas or [], cobrir=cobrir, cobrirTx=cobrirTx, prever=prever, graf=graf, fixos=fixos or {})

# ---------- sequências de verdade (conteudo/sequencias.json, do NCBI) ----------
import json
from pathlib import Path
ESP = {e["id"]: e for e in json.loads((Path(__file__).resolve().parent.parent / "conteudo" / "sequencias.json").read_text(encoding="utf-8"))["especies"]}
def dif(a, b, gene="cox1"): return sum(x != y for x, y in zip(ESP[a][gene], ESP[b][gene]))
def nomeEsp(i): return L(ESP[i]["pt"], ESP[i]["en"])

def caso(nome, depois="", antes="", espera="passa", porque=None):
    return {"nome": nome, "antes": cod(antes), "depois": cod(depois), "espera": espera, **({"porque": porque} if porque else {})}

def python(enunciado, arquivo, inicial, casos, solucao, explica, pistas, fixo=None, contexto=None):
    """A pessoa escreve Python de verdade. fixo = (arquivo, código) só para ler; se o caso precisar dele, vai em `antes`."""
    return _base("codigo", enunciado, explica, pistas, contexto, arquivo=cod(arquivo), inicial=cod(inicial), casos=casos, solucao=cod(solucao),
                 fixo={"arquivo": cod(fixo[0]), "codigo": cod(fixo[1])} if fixo else None)

def termo(t, d): return {"t": t, "d": d}

def missao(id, titulo, quem, abertura, ideia, termos, etapas, transf, regra, revisao, desafio=False):
    assert quem in ("platypus", "equidna", "tato", "lontra")
    assert len(etapas) == 2 and all(r["tipo"] == "escolha" for r in revisao) and revisao, id
    d = {"id": id, "mundo": int(id[1:3]), "titulo": titulo, "quem": quem, "abertura": abertura, "ideia": ideia, "termos": termos,
         "etapas": etapas, "transf": transf, "regra": regra, "revisao": revisao}
    if desafio: d["desafio"] = True
    return d

# ---------- mundos e atos (a ordem e os atos vêm do GDD e de conteudo/site.json) ----------
ATOS = [
    {"nome": L("Letras", "Letters"), "frase": L("Ler o DNA, passar para proteína e ver o que uma letra muda.", "Read DNA, turn it into protein and see what one letter changes.")},
    {"nome": L("Leituras", "Reads"), "frase": L("Guardar bem, medir a qualidade e pôr sequências lado a lado.", "Keep good records, measure quality and put sequences side by side.")},
    {"nome": L("Parentes", "Relatives"), "frase": L("Procurar em arquivos, montar árvores e medir genes em uso.", "Search archives, build trees and measure genes in use.")},
    {"nome": L("Cuidado", "Care"), "frase": L("Dizer o que se sabe, proteger quem doou e entregar o trabalho.", "Say what is known, protect the donors and deliver the work.")},
]
MUNDOS = [
    (1, "Letters", L("DNA, RNA, bases, pares e fitas", "DNA, RNA, bases, pairs and strands")),
    (2, "Message", L("Trincas, proteína e quadro de leitura", "Codons, protein and reading frame")),
    (3, "Slip", L("Troca, letra a mais, letra a menos e o efeito", "Swaps, insertions, deletions and their effect")),
    (4, "Notebook", L("FASTA, FASTQ, coordenadas e fichas de amostra", "FASTA, FASTQ, coordinates and sample records")),
    (5, "Blur", L("Qualidade, cobertura e variantes de verdade", "Quality, coverage and real variants")),
    (6, "Side by Side", L("Alinhamento: Needleman-Wunsch e Smith-Waterman", "Alignment: Needleman-Wunsch and Smith-Waterman")),
    (7, "Archive", L("Busca com BLAST, E-value e identificação de espécie", "BLAST search, E-value and species identification")),
    (8, "Relatives", L("Distâncias, árvores e bootstrap", "Distances, trees and bootstrap")),
    (9, "Activity", L("Expressão de genes, réplicas e muitos testes", "Gene expression, replicates and many tests")),
    (10, "Meaning", L("Classificar variantes e escrever com cuidado", "Classifying variants and writing with care")),
    (11, "Consent", L("Consentimento, privacidade e DNA de família", "Consent, privacy and family DNA")),
    (12, "Exhibit", L("Repetir, documentar e entregar", "Reproduce, document and deliver")),
]
