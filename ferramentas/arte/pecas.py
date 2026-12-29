"""Platypus.bio: as peças da tela. Personagens, retratos, molduras de células, botões corados, gavetas, selos, ícones, logo e imagem de compartilhar.
Uso: python3 pecas.py PASTA [grupo...]   (as fontes do logo vêm de fontes/, convertidas para TTF na pasta FONTES)"""
import os, sys
from concurrent.futures import ProcessPoolExecutor
from cenas import *
from bichos import platypus, equidna, tato, lontra, TODOS
from PIL import ImageFont
OUT = sys.argv[1] if len(sys.argv) > 1 else "."; FT = os.environ.get("FONTES", "/tmp/ft")
def grava(im, nome, q=86, tam=None):
    a = f"{OUT}/{nome}"; os.makedirs(os.path.dirname(a), exist_ok=True)
    if tam: im = im.resize(tam, Image.LANCZOS)
    im.save(a, **({"quality": q, "method": 5} if a.endswith("webp") else {"quality": 88} if a.endswith("jpg") else {"optimize": True}))
def figura(L, corante=1.0):
    """Figura solta que continua legível sobre qualquer fundo claro: o corpo é opaco."""
    return L.solta(corante)

def corpo(a):
    q, hu = a; im = figura(TODOS[q](hu, 2)); im.thumbnail((760, 760), Image.LANCZOS); grava(im, q + ("" if hu == "normal" else "-" + hu) + ".webp", 88)
RET = {"platypus": (372, 40, 252, "ambar"), "equidna": (196, 90, 240, "ambar"), "tato": (176, 34, 236, "verde"), "lontra": (62, 22, 256, "rosa")}
def retrato(a):
    q, hu = a; x, y, l, c = RET[q]; f = figura(TODOS[q](hu, 2, mao=False) if hu == "feliz" else TODOS[q](hu, 2)); L = Lamina(200, 200, 2, 5); L.corte(elipse(100, 100, 94, 94), c, .4, 15, .5, nucleo=.4, borda=1.3); d = L.fundo("pronto").convert("RGBA")
    k = f.crop((int(x * 2), int(y * 2), int((x + l) * 2), int((y + l) * 2))).resize((400, 400), Image.LANCZOS); d.alpha_composite(k)
    yy, xx = np.mgrid[0:400, 0:400]; al = np.clip((94.5 - np.hypot(xx / 2 - 100, yy / 2 - 100)) * 2, 0, 1) * 255; d.putalpha(Image.fromarray(al.astype(np.uint8))); grava(d, f"retrato-{q}" + ("" if hu == "normal" else "-" + hu) + ".webp", 88, (300, 300))

def anel(L, x, y, w, h, r, larg): # moldura: por fora menos por dentro
    a = L.mascara(ret(x, y, w, h, r)); b = L.mascara(ret(x + larg, y + larg, w - 2 * larg, h - 2 * larg, max(2, r - larg * .5)), .8); return a * (1 - b)
def moldura(a):
    """O painel de leitura é um corte de tecido: papel liso no meio, uma fileira de células na beira."""
    n, c1, c2, d = a; W, H = 760, 560; L = Lamina(W, H, 1.5, 9); p = ret(5, 5, W - 10, H - 10, 26); m = L.mascara(p)
    L.corte(anel(L, 5, 5, W - 10, H - 10, 26, 21), c1, d, 15, .85, nucleo=1.0, borda=0, varia=.32); L.corte(anel(L, 5, 5, W - 10, H - 10, 26, 5), c2, d * .9, 5, .5, borda=0); L.corte(anel(L, 24, 24, W - 48, H - 48, 14, 3.4), c2, d * .8, 5, .4, borda=0)
    cor = L.cor() * np.array([.995, .99, .975]); g = Image.fromarray((np.dstack([cor, m]) * 255).clip(0, 255).astype(np.uint8), "RGBA"); grava(g, f"cx-{n}.webp", 86)
def caixa(n):
    """Contornos de membrana: o tipo de traço diz o estado, não só a cor."""
    W, H = 200, 120; L = Lamina(W, H, 2, 6)
    def linha(x, larg, cor, dens): L.corte(anel(L, x, x, W - 2 * x, H - 2 * x, 17, larg), cor, dens, 5, .5, borda=0, varia=.2)
    papel = L.mascara(ret(6, 6, W - 12, H - 12, 17))
    if n == "linha": linha(6, 3.0, "violeta", 1.0); linha(11.5, 1.6, "violeta", .5)
    if n == "forte": linha(5, 7, "tinta", .85); linha(14, 1.8, "violeta", .8)
    if n == "certa": linha(5, 5, "tinta", .95); linha(13, 3, "verde", 1.6)
    if n == "errada":
        for x0, y0, x1, y1, k in ((14, 8, 186, 8, 8), (14, 112, 186, 112, 8), (8, 14, 8, 106, 5), (192, 14, 192, 106, 5)): L.corte([fita([(x0 + (x1 - x0) * (i + .12) / k, y0 + (y1 - y0) * (i + .12) / k), (x0 + (x1 - x0) * (i + .82) / k, y0 + (y1 - y0) * (i + .82) / k)], [5, 5]) for i in range(k)], "tinta", .9, 5, .4, borda=0)
    if n == "pontos": L.chapa([elipse(x, y, 2.6, 2.6, n=14) for x in np.linspace(12, 188, 20) for y in (9, 111)] + [elipse(x, y, 2.6, 2.6, n=14) for x in (9, 191) for y in np.linspace(12, 108, 11)[1:-1]], "tinta", .9, .4)
    if n == "botao": linha(6, 4.4, "tinta", .8)
    tinta = {"forte": .07, "botao": 0}.get(n, 0); c = L.cor()
    if tinta: c = c * (1 - papel[..., None] * tinta * np.array([.7, 1, .25]))
    grava(Image.fromarray((np.dstack([c * np.array([.992, .988, .973]), np.maximum(papel, L.alfa)]) * 255).clip(0, 255).astype(np.uint8), "RGBA"), ("btn-linha" if n == "botao" else f"cx-{n}") + ".webp", 88)
def botao(_):
    """O botão cheio é uma tira de tecido bem corada: escura o bastante para letra branca em qualquer ponto."""
    W, H = 300, 60; L = Lamina(W, H, 3, 4); p = curva([(6, 10), (12, 4), (80, 3), (170, 5), (288, 3), (296, 12), (297, 48), (288, 57), (150, 56), (12, 57), (4, 48)]); m = L.mascara(p); L.chapa(p, "tinta", .62, 1); L.corte(p, "violeta", .75, 13, .7, nucleo=.35, borda=1.0)
    c = np.minimum(L.cor(), np.array([.42, .27, .56])); im = Image.fromarray((np.dstack([c, m]) * 255).clip(0, 255).astype(np.uint8), "RGBA")
    for n, x0, x1 in (("ini", 0, 40), ("meio", 40, 250), ("fim", 250, 300)):
        q = im.crop((x0 * 3, 0, x1 * 3, H * 3)); t = np.array(q).astype(np.float32); w = t.shape[1]; e = np.linspace(0, 1, w // 4)  # as pontas se desfazem sobre o meio: sem emenda à vista
        if n == "ini": t[:, -len(e):, 3] *= e[::-1]
        if n == "fim": t[:, :len(e), 3] *= e
        grava(Image.fromarray(t.astype(np.uint8), "RGBA"), f"btn-{n}.webp", 90)
    grava(im.crop((0, 0, 900, 180)).resize((480, 120), Image.LANCZOS), "carimbo.webp", 90)
def barra(i):
    L = Lamina(60, 640, 1.5, 20 + i); L.corte(curva([(5, 14), (12, 5), (30, 3), (48, 5), (55, 14), (56, 330), (56, 660), (4, 660), (4, 330)]), "violeta", 1.0, 13, .7, nucleo=.7); L.corte(curva([(5, 14), (12, 5), (30, 3), (48, 5), (55, 14), (56, 330), (56, 660), (4, 660), (4, 330)]), ("rosa", "azul", "violeta")[i], .25, 20, .3); grava(figura(L), f"barra-{i}.webp", 84)

def mesa_luz(_):
    """O fundo da página: a mesa de luz, com cortes enormes e quase sem corante chegando pelos cantos."""
    W, H = 1600, 1000; L = Lamina(W, H, 1, 3)
    for cx, cy, r, c in ((40, 210, 300, ("verde", "rosa", "violeta")), (1590, 780, 340, ("rosa", "azul", "violeta"))): caule(L, cx, cy, r, c, 9, .55)
    L.corte(curva([(1290, -40), (1700, -60), (1680, 190), (1500, 150), (1360, 60)]), "azul", .5, 26, .6, nucleo=.5); L.corte(curva([(-60, 830), (120, 800), (260, 900), (330, 1060), (-80, 1060)]), "ambar", .7, 26, .6, nucleo=.5)
    c = np.exp(-L.od * .42); yy, xx = np.mgrid[0:H, 0:W]; luz = (1.0 - .07 * np.hypot((xx - W / 2) / W, (yy - H * .42) / H))[..., None]; grava(Image.fromarray((c * np.array([.965, .955, .98]) * luz * 255).clip(0, 255).astype(np.uint8)), "mesa-luz.webp", 78)
def mesa_luz_cel(_):
    """A mesa de luz em pé, para o celular: os cortes entram pelos cantos e pelas laterais, onde a tela estreita mostra."""
    W, H = 780, 1560; L = Lamina(W, H, 1, 5)
    for cx, cy, r, c in ((20, 250, 250, ("verde", "rosa", "violeta")), (790, 1180, 290, ("rosa", "azul", "violeta"))): caule(L, cx, cy, r, c, 9, .55)
    L.corte(curva([(520, 60), (640, 100), (840, 60), (840, 420), (700, 400), (610, 260)]), "azul", .55, 26, .6, nucleo=.5); L.corte(curva([(-60, 1290), (110, 1270), (270, 1400), (330, 1620), (-80, 1620)]), "ambar", .75, 26, .6, nucleo=.5)
    L.corte(curva([(-60, 720), (70, 700), (120, 820), (60, 960), (-60, 970)]), "violeta", .5, 24, .6, nucleo=.5)
    c = np.exp(-L.od * .42); yy, xx = np.mgrid[0:H, 0:W]; luz = (1.0 - .06 * np.hypot((xx - W / 2) / W, (yy - H * .42) / H))[..., None]; grava(Image.fromarray((c * np.array([.965, .955, .98]) * luz * 255).clip(0, 255).astype(np.uint8)), "mesa-luz-cel.webp", 78)
def gaveta(k):
    """O armário: cada parte é uma gaveta de madeira vista de cima, com o fundo escuro onde ficam as lâminas."""
    W, H = 1240, 620; L = Lamina(W, H, 1, 40 + k); L.corte([(-20, -20), (W + 20, -20), (W + 20, H + 20), (-20, H + 20)], "castanho", 1.25, 26, .5, alonga=(5, .7), varia=.24); L.corte([(-20, -20), (W + 20, -20), (W + 20, H + 20), (-20, H + 20)], ("rosa", "azul", "verde", "ambar")[k - 1], .22, 60, .2, borda=0)
    grava(L.fundo("pronto"), f"gaveta-{k}.webp", 74)
def fundo_gaveta(_):
    L = Lamina(600, 400, 1, 8); L.chapa([(-20, -20), (620, -20), (620, 420), (-20, 420)], "tinta", .55, 0); L.corte([(-20, -20), (620, -20), (620, 420), (-20, 420)], "violeta", .75, 20, .45, alonga=(3.4, .8), borda=0, varia=.2); grava(L.fundo("pronto"), "gaveta-fundo.webp", 74)

def rio(_):
    """A abertura: o rio atravessa a tela toda. A água é um corte com beira de membrana embaixo; a margem entra pela direita e segura o Platypus."""
    W, H = 1920, 620; L = Lamina(W, H, 1.2, 12); onda = lambda y, a, f, p: [(x, y + a * sin(x / f + p)) for x in range(-60, W + 100, 60)]
    f = lambda y, a, fr, p, y2, a2, p2: np.array(onda(y, a, fr, p) + onda(y2, a2, 71, p2)[::-1])
    L.corte(f(424, 12, 96, .3, 560, 8, 0), "azul", .46, 18, .6, alonga=(3, .7), nucleo=.3); L.corte(f(478, 13, 110, 1.8, 588, 8, 1.4), "verde", .40, 18, .6, alonga=(3, .7), nucleo=.3); L.corte(f(530, 10, 92, 3.1, 603, 7, 2.6), "azul", .66, 15, .6, alonga=(3, .7), nucleo=.3)
    helice(L, (640, 540), (1240, 536), 36, 3.6, larg=14, escada=7, dens=.9)
    for x, y, t in ((1498, 420, 210), (1546, 416, 236), (1604, 414, 250), (1700, 408, 180), (1812, 404, 330), (1862, 402, 230), (1096, 470, 104)): L.corte(fita([(x, y), (x - 6, y - t * .5), (x + 10, y - t)], [9, 8, 5]), "verde", .9, 6, .6, apaga=.4); L.corte(elipse(x + 10, y - t - 22, 10, 30, 4), "castanho", 1.1, 5, .6, apaga=.6); folha(L, (x - 2, y - t * .25), (x - 58, y - t * .62), 20, "verde", .8, 6)
    L.corte(curva([(1046, 498), (1090, 462), (1190, 440), (1330, 428), (1500, 412), (1700, 402), (1990, 392), (1990, 548), (1780, 556), (1560, 546), (1400, 556), (1230, 542), (1100, 528)]), "castanho", .95, 17, .6, alonga=(2.4, .8), nucleo=.3, apaga=.93)
    for x, y, r, c in ((1128, 236, 50, ("rosa", "azul", "violeta")), (1240, 182, 32, ("azul", "rosa", "violeta")), (1344, 196, 25, ("ambar", "verde", "violeta"))): caule(L, x, y, r, c, 8 if r > 50 else 6, .75)
    grava(figura(L), "rio.webp", 80, (1920, 620))

# ---------- selos e ícones da mesa ----------
def microscopio(L, x, y, e=1):
    P = lambda *q: [(x + a * e, y + b * e) for a, b in q]; tr = lambda q, w: fita(P(*q), [v * e for v in w])
    L.corte(curva(P((-30, 40), (0, 34), (34, 40), (36, 48), (-32, 48))), "tinta", .8, 5, .5, apaga=.8); L.corte(tr([(18, 40), (36, 14), (22, -18), (4, -28)], [9, 9, 8, 7]), "violeta", 1.1, 5, .6, apaga=.7); L.corte(tr([(-26, 20), (26, 20)], [6, 6]), "tinta", .9, 4, .4, apaga=.8); L.corte(tr([(-14, 12), (6, -40)], [13, 13]), "azul", 1.1, 5, .6, apaga=.9); L.corte(tr([(3, -34), (9, -50)], [18, 18]), "tinta", .8, 4, .5, apaga=.9); L.chapa(P((-18, 17), (2, 17), (2, 15), (-18, 15)), "rosa", 1.6, 0)
def lupa(L, x, y, r): L.clarao(elipse(x, y, r, r), .9); L.corte(elipse(x, y, r, r), "rosa", .35, r * .3, .6, nucleo=.6); L.corte(fita([(x + r * .7, y + r * .7), (x + r * 1.75, y + r * 1.75)], [r * .3, r * .34]), "tinta", 1.0, 5, .5, apaga=.9); a = L.mascara(elipse(x, y, r * 1.14, r * 1.14)) * (1 - L.mascara(elipse(x, y, r * .92, r * .92))); L.corte(a, "tinta", 1.0, 5, .5, borda=0)
def seta(L, pts, w, c="tinta", d=1.0):
    L.corte(fita(pts, [w] * len(pts)), c, d, 5, .5, apaga=.8); a, b = np.array(pts[-2]), np.array(pts[-1]); v = (b - a) / np.linalg.norm(b - a); n = np.array([-v[1], v[0]]); L.corte([b + v * w * 1.7, b + n * w * 1.6 - v * w * .4, b - n * w * 1.6 - v * w * .4], c, d, 5, .5, apaga=.8, borda=.4)
SELO = {"primeira": "rosa", "ato-1": "verde", "ato-2": "azul", "ato-3": "ambar", "ato-4": "rosa", "cacador": "verde", "provas": "azul", "transferir": "ambar", "calibrado": "rosa", "revisao": "verde", "sequencia": "azul", "projeto": "ambar", "oficina": "rosa"}
def selo(n):
    L = Lamina(160, 160, 2, 60 + list(SELO).index(n)); c = SELO[n]; q = 80; L.corte(elipse(q, q, 72, 72), c, .42, 12, .5, nucleo=.0, borda=1.4); L.corte(L.mascara(elipse(q, q, 75, 75)) * (1 - L.mascara(elipse(q, q, 69, 69))), "violeta", 1.1, 5, .5, borda=0)
    if n == "primeira": L.corte(elipse(q, q, 40, 38), "rosa", .8, 12, .7, borda=1.2, apaga=.8); L.corte(elipse(q - 4, q, 17, 16), "violeta", 1.3, 6, .6, apaga=.6)
    if n == "ato-1": helice(L, (36, 108), (126, 52), 20, 1.6, larg=10, escada=6)
    if n == "ato-2":
        for i, k in enumerate((-9, 7)): p = mexe([(q - 21, q - 40), (q + 21, q - 40), (q + 21, q + 40), (q - 21, q + 40)], ang=k, em=(q, q)) + [i * 14 - 7, 0]; L.clarao(p, .85, 1); L.chapa(p, "azul", .3, 0); L.chapa([fita([p[j], p[(j + 1) % 4]], [3, 3]) for j in range(4)], "tinta", .8, 0)
        caule(L, q + 8, q + 6, 16, ("rosa", "azul", "tinta"), 6, 1.1)
    if n == "ato-3": g = lambda p, w: L.corte(fita(p, w), "castanho", 1.2, 5, .6, apaga=.7); g([(q, 124), (q, 96)], [13, 12]); g([(q, 100), (58, 82), (48, 58)], [11, 9, 8]); g([(q, 100), (102, 80), (114, 58)], [11, 9, 8]); g([(100, 82), (88, 66), (84, 50)], [8, 7, 7]); [L.corte(elipse(x, y, 13, 13), k, 1, 6, .6, borda=1.1, apaga=.9) for x, y, k in ((47, 50, "verde"), (83, 42, "azul"), (116, 50, "rosa"))]
    if n == "ato-4": L.clarao(ret(48, 38, 64, 84, 5), .9, 1); L.corte(ret(48, 38, 64, 84, 5), "ambar", .4, 6, .3, borda=.9); L.chapa([fita([(58, y), (r, y)], [3.4, 3]) for y, r in ((54, 102), (66, 102), (78, 88))] + [fita([(58, 104), (68, 94), (76, 108), (86, 96), (102, 102)], [2, 4, 3, 4, 2])], "tinta", 1.1, .4)
    if n == "cacador": lupa(L, 70, 68, 27)
    if n == "provas": L.corte(fita([(46, 82), (70, 108), (118, 52)], [12, 15, 11]), "tinta", 1.0, 6, .6, apaga=.8)
    if n == "transferir": L.corte(elipse(46, 100, 17, 17), "violeta", 1.0, 7, .6, apaga=.8, borda=1.2); seta(L, [(54, 78), (76, 58), (104, 62)], 9)
    if n == "calibrado": [L.corte(L.mascara(elipse(q, q, r, r)) * (1 - L.mascara(elipse(q, q, r - 7, r - 7))), "tinta", 1.0, 5, .5, borda=0) for r in (44, 27)]; L.corte(elipse(q, q, 10, 10), "rosa", 1.6, 5, .5, apaga=.8)
    if n == "revisao": L.corte(fita([(q + 38 * cos(a), q + 38 * sin(a)) for a in np.linspace(.5, 5.3, 12)], [10] * 3), "tinta", 1, 5, .5, apaga=.8); L.corte([(118, 38), (112, 74), (86, 50)], "tinta", 1, 5, .5, apaga=.8, borda=.4)
    if n == "sequencia": contas(L, [(48, 92), (80, 78), (112, 64)], 19, ["rosa", "violeta", "azul"], 1.2)
    if n in ("projeto",): cola(L, platypus, q, q + 4, .215, "feliz")
    if n == "oficina": microscopio(L, q - 4, q + 2, .92)
    grava(figura(L), f"selos/{n}.webp", 88, (260, 260))
def icone_mesa(n):
    L = Lamina(160, 160, 2, 80); q = 80
    if n == "oficina": microscopio(L, q - 4, q + 14, 1.22)
    if n == "platypus": cola(L, platypus, q, q + 4, .26)
    if n == "revisao":
        for i, (a, c) in enumerate(((-16, "verde"), (-2, "ambar"), (13, "rosa"))): p = mexe([(q - 25, q - 55), (q + 25, q - 55), (q + 25, q + 55), (q - 25, q + 55)], ang=a, em=(q, q + 50)) + [i * 18 - 18, 0]; L.clarao(p, .92, 1); L.chapa(p, "azul", .3, 0); L.chapa([fita([p[j], p[(j + 1) % 4]], [2.6, 2.6]) for j in range(4)], "tinta", .8, 0); m = p.mean(0); caule(L, m[0], m[1] + 14, 17, (c, "azul", "tinta"), 6, 1.1)
    if n == "diario":
        for s_ in (-1, 1): p = curva([(q, 48), (q + s_ * 30, 38), (q + s_ * 60, 46), (q + s_ * 60, 118), (q + s_ * 30, 112), (q, 122)]); L.corte(p, "ambar", .32, 7, .25, borda=1.4); L.chapa([fita([(q + s_ * 14, y), (q + s_ * 48, y - 3)], [2.6, 2]) for y in (66, 78, 90)], "tinta", .7, .6)
        L.corte(fita([(q, 46), (q, 124)], [7, 7]), "violeta", 1.2, 4, .5); L.corte(fita([(18, 48), (18, 120), (50, 116), (q, 126), (110, 116), (142, 120), (142, 48)], [5] * 3), "violeta", 1.1, 4, .5); folha(L, (96, 108), (134, 62), 20, "verde", 1, 5)
    if n == "conquistas": L.corte(ret(22, 26, 116, 108, 10), "castanho", 1.0, 9, .5, alonga=(3, .7)); [(L.clarao(elipse(x, y, 20, 20), .95, 1), caule(L, x, y, 20, c, 6, 1)) for (x, y), c in zip(((54, 58), (106, 58), (54, 104), (106, 104)), (("rosa", "azul", "tinta"), ("verde", "rosa", "tinta"), ("azul", "rosa", "tinta"), ("ambar", "verde", "tinta")))]
    if n == "certificado": L.corte(ret(32, 22, 96, 112, 6), "ambar", .34, 8, .25, borda=1.6); L.chapa([fita([(46, y), (r, y)], [4, 3.4]) for y, r in ((44, 114), (60, 114), (76, 92))], "tinta", .8, .5); L.corte([(92, 106), (120, 106), (122, 146), (107, 134), (92, 146)], "rosa", 1.3, 5, .5, apaga=.8); caule(L, 106, 104, 21, ("violeta", "rosa", "tinta"), 7, 1.2)
    grava(figura(L), f"mesa/{n}.webp", 88, (260, 260))
def logo(_):
    f = ImageFont.truetype(f"{FT}/vollkorn.ttf", 200); L = Lamina(1232, 260, 1, 5); i = Image.new("L", (1232, 260), 0); d = ImageDraw.Draw(i); x = 16
    cs = ["violeta", "azul", "rosa", "violeta", "verde", "rosa", "azul", "violeta", "tinta", "rosa", "azul", "violeta"]
    for k, l in enumerate("Platypus.bio"):
        i = Image.new("L", (1232, 260), 0); ImageDraw.Draw(i).text((x, 186), l, font=f, fill=255, anchor="ls"); m = np.asarray(i, np.float32) / 255; yy, xx = np.mgrid[0:260, 0:1232]; m = map_coordinates(m, [yy + L.treme[1] * .8, xx + L.treme[0] * .8], order=1); L.corte(m, "tinta", .42, 11, .3, borda=.4); L.corte(m, cs[k], 1.25, 11, .7, nucleo=.5, borda=.9); x += f.getlength(l) - 1
    print("logo", x); grava(figura(L), "logo.webp", 90)
def icones(_):
    f = figura(platypus("normal", 2)); x, y, l = 384, 46, 236; L = Lamina(256, 256, 2, 3); L.corte([(-20, -20), (280, -20), (280, 280), (-20, 280)], "rosa", .5, 26, .5, nucleo=.5, borda=0); d = L.fundo("pronto").convert("RGBA"); d.alpha_composite(f.crop((x * 2, y * 2, (x + l) * 2, (y + l) * 2)).resize((512, 512), Image.LANCZOS)); d = d.convert("RGB")
    for n, t in (("icone-512", 512), ("icone-192", 192), ("apple-touch-icon", 180), ("favicon-32", 32)): grava(d, f"{n}.png", tam=(t, t))
def og(_):
    a = lambda n: Image.open(f"{OUT}/{n}.webp").convert("RGBA"); im = a("mesa-luz").resize((1200, 750)).crop((0, 60, 1200, 690)); r = a("rio"); r.paste((0, 0, 0, 0), (980, 120, 1390, 296)); im.alpha_composite(r.crop((700, 0, 1900, r.height)), (0, 10)); 0; p = a("platypus"); p = p.resize((560, int(560 * p.height / p.width))); im.alpha_composite(p, (600, 190)); l = a("logo"); l = l.resize((590, int(590 * l.height / l.width))); im.alpha_composite(l, (48, 110))
    f = ImageFont.truetype(f"{FT}/atkinson-hyperlegible.ttf", 36); d = ImageDraw.Draw(im); [d.text((60, 246 + i * 46), t, font=f, fill="#2a1c3a") for i, t in enumerate(("Um jogo para aprender", "DNA e bioinformática"))]; grava(im.convert("RGB"), "og.jpg")
G = {"corpo": (corpo, [("platypus", h) for h in ("normal", "pisca", "feliz", "preocupa", "explica")] + [(q, "normal") for q in ("equidna", "tato", "lontra")]), "retrato": (retrato, [("platypus", "normal"), ("platypus", "feliz"), ("platypus", "preocupa"), ("equidna", "normal"), ("tato", "normal"), ("lontra", "normal")]),
     "moldura": (moldura, [("painel", "rosa", "violeta", .85), ("painel-2", "azul", "violeta", .85), ("painel-3", "verde", "tinta", .85), ("painel-4", "ambar", "castanho", .95)]), "caixa": (caixa, ["linha", "forte", "certa", "errada", "pontos", "botao"]), "botao": (botao, [0]), "barra": (barra, [0, 1, 2]), "mesaluz": (mesa_luz, [0]), "mesaluzcel": (mesa_luz_cel, [0]), "gaveta": (gaveta, [1, 2, 3, 4]), "fundo": (fundo_gaveta, [0]), "rio": (rio, [0]),
     "selo": (selo, list(SELO)), "mesa": (icone_mesa, ["oficina", "platypus", "revisao", "diario", "conquistas", "certificado"]), "logo": (logo, [0]), "icones": (icones, [0])}
if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex: [x.result() for x in [ex.submit(G[k][0], a) for k in (sys.argv[2:] or G) if k != "og" for a in G[k][1]]]
    if not sys.argv[2:] or "og" in sys.argv[2:]: og(0)
