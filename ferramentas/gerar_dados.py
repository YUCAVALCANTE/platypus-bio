"""Tira dos genomas mitocondriais do NCBI (RefSeq) os trechos de cox1 e cytb usados no jogo e grava conteudo/sequencias.json.
Precisa do BLAST+ e do banco de RefSeq mitocondrial: BLASTDB=/pasta python3 ferramentas/gerar_dados.py. O jogo não roda isto; o resultado já vem no repositório."""
import json, subprocess, sys, tempfile, os
from pathlib import Path
from Bio.Seq import Seq
R = Path(__file__).resolve().parent.parent
ESP = [("ornitorrinco", "NC_000891.1", "Ornithorhynchus anatinus", "Ornitorrinco", "Platypus"), ("equidna", "NC_003321.1", "Tachyglossus aculeatus", "Equidna", "Echidna"), ("zaglosso", "NC_006364.1", "Zaglossus bruijni", "Equidna-de-bico-longo", "Long-beaked echidna"),
 ("canguru", "NC_027424.1", "Macropus giganteus", "Canguru-cinzento", "Grey kangaroo"), ("gamba", "NC_057516.1", "Didelphis aurita", "Gambá-de-orelha-preta", "Big-eared opossum"), ("humano", "NC_012920.1", "Homo sapiens", "Ser humano", "Human"), ("boi", "NC_006853.1", "Bos taurus", "Boi", "Cow"), ("cachorro", "NC_002008.4", "Canis lupus familiaris", "Cachorro", "Dog"), ("lontra", "NC_079649.1", "Lontra longicaudis", "Lontra neotropical", "Neotropical otter"),
 ("galinha", "NC_053523.1", "Gallus gallus", "Galinha", "Chicken"), ("pato", "NC_009684.1", "Anas platyrhynchos", "Pato-real", "Mallard"),
 ("curimba", "NC_024939.1", "Prochilodus lineatus", "Curimba", "Streaked prochilod"), ("pirarucu", "NC_010570.1", "Arapaima gigas", "Pirarucu", "Arapaima"), ("salmao", "NC_001960.1", "Salmo salar", "Salmão", "Atlantic salmon"), ("panga", "NC_021752.1", "Pangasianodon hypophthalmus", "Panga", "Striped catfish"),
 ("sardinha", "NC_088024.1", "Sardinella brasiliensis", "Sardinha-verdadeira", "Brazilian sardinella"), ("tubarao", "NC_022819.1", "Prionace glauca", "Tubarão-azul", "Blue shark"), ("merluza", "NC_088010.1", "Merluccius hubbsi", "Merluza-argentina", "Argentine hake"), ("atum", "NC_014061.1", "Thunnus albacares", "Atum-amarelo", "Yellowfin tuna"), ("bacalhau", "NC_002081.1", "Gadus morhua", "Bacalhau-do-atlântico", "Atlantic cod"), ("espadarte", "NC_012677.1", "Xiphias gladius", "Espadarte", "Swordfish")]
sh = lambda *a, **k: subprocess.run(a, check=True, capture_output=True, text=True, **k).stdout
def genoma(ac): f = sh("blastdbcmd", "-db", "mito", "-entry", ac); c, *l = f.split("\n"); return c[1:], "".join(l).upper()
prot = {g: "".join(sh("blastdbcmd", "-db", "swissprot", "-entry", a).split("\n")[1:]) for g, a in (("cox1", "Q36452.1"), ("cytb", "Q36461.1"))}
sai = []
for id, ac, lat, pt, en in ESP:
    cab, g = genoma(ac); assert lat.split()[0] in cab, cab; e = {"id": id, "ac": ac, "latim": lat, "pt": pt, "en": en, "tam": len(g)}
    with tempfile.TemporaryDirectory() as d:
        Path(d, "g.fa").write_text(">g\n" + g + "\n")
        for gene, p in prot.items():
            Path(d, "q.fa").write_text(">q\n" + p + "\n"); o = sh("tblastn", "-query", d + "/q.fa", "-subject", d + "/g.fa", "-db_gencode", "2", "-seg", "no", "-outfmt", "6 qstart qend sstart send qseq sseq pident")
            h = o.split("\n")[0].split("\t"); qi, qf, si, sf = map(int, h[:4]); e.setdefault("achou", {})[gene] = [qi, qf, si, sf, float(h[6]), h[4].count("-") + h[5].count("-")]
            ini = si - 1 - (qi - 1) * 3; e[gene] = g[ini:ini + 3 * len(p)]; e[gene + "Ini"] = ini + 1
    sai.append(e)
for e in sai: print(e["id"], e["tam"], e["achou"], str(Seq(e["cox1"][:660]).translate(2)).count("*"), str(Seq(e["cytb"][:1100]).translate(2)).count("*"))
json.dump({"fonte": "NCBI RefSeq, banco mitocondrial de outubro de 2026", "especies": [{**{k: e[k] for k in ("id", "ac", "latim", "pt", "en", "tam", "cox1Ini")}, "cox1": e["cox1"][:657], "cytb": e["cytb"][12:1110]} for e in sai]}, open(sys.argv[1] if len(sys.argv) > 1 else R / "conteudo/sequencias.json", "w"), ensure_ascii=False, separators=(",", ":"))
