"""Platypus.bio: as doze cenas do armário, uma por mundo, em três estados: sem corante, um corante e todos os corantes.
Uso: python3 cenas.py PASTA [números]"""
import sys
from tecido import *
W, H = 620, 446
cos, sin, pi = math.cos, math.sin, math.pi

def caule(L, cx, cy, r, cores=("verde", "rosa", "violeta"), feixes=8, dens=.8, ang0=0, r2=None):
    """Corte de um caule: pele, córtex, feixes de vasos em roda e miolo."""
    r2 = r2 or r; L.corte(elipse(cx, cy, r, r2), cores[0], dens, r * .085, .7, nucleo=.0, borda=1.2)
    L.corte(elipse(cx, cy, r * .50, r2 * .50), "ambar", dens * .55, r * .13, .7, borda=0)
    for k in range(feixes):
        a = ang0 + 2 * pi * k / feixes; x, y = cx + r * .64 * cos(a), cy + r2 * .64 * sin(a); g = math.degrees(a)
        L.corte(elipse(x, y, r * .19, r * .12, g), cores[1], dens * 1.1, r * .045, .8, borda=.6, apaga=.7)
        L.chapa([elipse(x + r * d * cos(a) - r * e * sin(a), y + r * d * sin(a) + r * e * cos(a), r * .028, r * .028, n=14) for d in (-.10, -.02) for e in (-.05, .05)], cores[2], 1.1, 0)
def folha(L, p0, p1, larg, cor="verde", dens=.8, cel=8, nerv="violeta"):
    a = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); d = math.hypot(p1[0] - p0[0], p1[1] - p0[1]); q = lambda t, s: (p0[0] + d * t * cos(a) - s * sin(a), p0[1] + d * t * sin(a) + s * cos(a))
    L.corte(curva([q(0, 0), q(.18, larg * .34), q(.45, larg * .5), q(.78, larg * .3), q(1, 0), q(.78, -larg * .3), q(.45, -larg * .5), q(.18, -larg * .34)]), cor, dens, cel, .65, nucleo=.35)
    L.chapa([fita([q(.0, 0), q(.5, 0), q(.97, 0)], [larg * .06, larg * .045, larg * .01])] + [fita([q(t, 0), q(t + .11, s * larg * .2), q(t + .19, s * larg * .34 * (1 - t * .55))], [larg * .03, larg * .02, larg * .006]) for t in (.15, .3, .45, .6) for s in (1, -1)], nerv, .6, .3)
def helice(L, p0, p1, amp, voltas, cor1="violeta", cor2="azul", larg=13, bases=("rosa", "verde", "ambar", "azul"), marca=None, dens=1.0, fase=0, escada=6):
    a = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); d = math.hypot(p1[0] - p0[0], p1[1] - p0[1]); q = lambda t, s: (p0[0] + d * t * cos(a) - s * sin(a), p0[1] + d * t * sin(a) + s * cos(a)); f = lambda t: 2 * pi * voltas * t + fase; n = int(voltas * escada)
    for k in range(n):
        t = (k + .5) / n; s = amp * sin(f(t)); u = -s
        if abs(s) < amp * .22: continue
        c = bases[(k * 7 + k // 3) % 4]; par = {"rosa": "verde", "verde": "rosa", "ambar": "azul", "azul": "ambar"}[c]; g = larg * .62; forte = marca == k
        for (x0, x1, cc) in ((s, 0, c), (0, u, par)): L.corte(fita([q(t, x0), q(t, x1)], [g * (1.7 if forte else 1)] * 2), "tinta" if forte else cc, dens * (1.1 if forte else .95), 4, .4, borda=.6, apaga=.6)
    # hélice de mão direita, como a do DNA comum: quem passa na frente desce para a direita
    T = np.linspace(0, 1, int(voltas * 28) + 2)
    for frente in (False, True):
        for s, c in ((1, cor1), (-1, cor2)):
            tr, k = [], 0
            while k < len(T):
                if (s * cos(f(T[k])) > 0) != frente: k += 1; continue
                j = k
                while j + 1 < len(T) and (s * cos(f(T[j + 1])) > 0) == frente: j += 1
                tr.append(T[max(0, k - 1):min(len(T), j + 2)]); k = j + 1
            for t_ in tr:
                if len(t_) > 2: L.corte(fita([q(t, s * amp * sin(f(t))) for t in t_], [larg] * 3, 3), c, dens * (1 if frente else .72), 4.6, .6, borda=.9, apaga=.9 if frente else .2)
def contas(L, pts, r, cores, dens=1.0):
    for (x, y), c in zip(pts, cores): L.corte(elipse(x, y, r, r * .96), c, dens, r * .5, .6, nucleo=.0, borda=.9, apaga=.5)
def ret(x, y, w, h, r=6): return np.concatenate([[(cx + r * cos(t), cy + r * sin(t)) for t in np.linspace(a, a + pi / 2, 6)] for cx, cy, a in ((x + w - r, y + h - r, 0), (x + r, y + h - r, pi / 2), (x + r, y + r, pi), (x + w - r, y + r, 1.5 * pi))])
def ficha(L, x, y, w, h, ang=0, cor="ambar", dens=.5): # etiqueta de papel
    p = mexe([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], ang=ang, em=(x, y)); L.chapa(p, "cinza", .2, .3, apaga=.9); L.corte(p, cor, dens, 3.4, .25, borda=.8, varia=.1, treme=.5)
def vidro(L, x, y, w, h, ang=0, dens=.45): # lâmina vista de cima
    p = mexe([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], ang=ang, em=(x, y)); L.chapa(p, "azul", dens * .4, 0, apaga=.45); L.chapa([fita([p[i], p[(i + 1) % 4]], [2.4, 2.4]) for i in range(4)], "azul", .9, 0)

def c01(L): # a célula, o núcleo e o fio que sai dele
    L.corte(curva([(30, 230), (60, 100), (170, 44), (300, 60), (372, 150), (360, 290), (270, 392), (130, 398), (52, 330)]), "rosa", .55, 24, .5, nucleo=0, borda=.8, varia=.18)
    for x, y, a in ((110, 130, 30), (300, 130, -40), (110, 320, -30), (285, 320, 20), (70, 225, 80)): L.corte(elipse(x, y, 27, 13, a), "verde", .95, 5, .7, borda=1.1); L.chapa([fita([mexe([(x - 16 + 8 * i, y - 8)], ang=a, em=(x, y))[0], mexe([(x - 12 + 8 * i, y + 8)], ang=a, em=(x, y))[0]], [2, 2]) for i in range(5)], "tinta", .5, 0)
    L.corte(elipse(200, 220, 84, 80), "violeta", .85, 11, .7, nucleo=0, borda=1.2, apaga=.5); L.corte(elipse(180, 200, 22, 20), "tinta", .7, 5, .5)
    for s in (1, -1): L.corte(fita([(226 - s * 26, 196), (226, 230), (226 - s * 24, 268)], [17, 13, 17]), "azul", 1.1, 5, .6, apaga=.3)
    helice(L, (270, 250), (604, 352), 38, 2.6, larg=13, escada=7)
def c02(L): # o ribossomo lê a fita e a cadeia sai
    L.corte(fita([(6, 300), (150, 312), (330, 304), (480, 316), (614, 300)], [16] * 3), "violeta", 1.0, 5, .6)
    cs = ["rosa", "verde", "ambar", "azul"]
    for k in range(27): x = 18 + k * 22.4; y = 300 + 6 * sin(x / 60); L.corte(fita([(x, y - 6), (x, y - 34)], [11, 11]), cs[(k * 5 + k // 4) % 4], 1.0, 4, .4, borda=.8)
    L.corte(curva([(196, 250), (208, 150), (262, 92), (340, 84), (412, 124), (436, 190), (430, 262), (372, 282), (258, 280)]), "azul", .62, 13, .7, nucleo=.7); L.corte(curva([(212, 300), (262, 286), (376, 288), (424, 304), (400, 352), (320, 368), (240, 352)]), "verde", .75, 11, .7, nucleo=.7)
    p = [(328 + 0 * k, 0) for k in range(1)]; p = [(330, 232), (326, 200), (318, 168), (302, 140), (276, 118), (244, 104), (212, 94), (180, 92), (150, 102), (128, 124), (120, 154), (134, 182), (160, 194), (186, 184)]
    contas(L, p, 17, ["rosa", "ambar", "rosa", "verde", "azul", "ambar", "rosa", "violeta", "verde", "ambar", "azul", "rosa", "verde", "ambar"], 1.15)
def c03(L): # três trincas; numa delas uma letra saltou e a cadeia dobra
    cs = {"A": "rosa", "T": "verde", "G": "ambar", "C": "azul"}; seq = "GAGCTTACG"
    for k, l in enumerate(seq):
        x = 66 + k * 61 + (k // 3) * 0; y = 170 + 10 * sin(k * .8); fora = k == 4
        if fora: L.chapa(curva([(x - 21, y - 40), (x + 21, y - 40), (x + 21, y + 40), (x - 21, y + 40)]), "cinza", .4, .4); x, y = x + 16, 306
        L.corte(mexe(curva([(x - 22, y - 38), (x, y - 44), (x + 22, y - 38), (x + 24, y), (x + 20, y + 38), (x, y + 43), (x - 21, y + 38), (x - 24, y)]), ang=24 if fora else 0, em=(x, y)), "tinta" if fora else cs[l], .95, 7, .65, nucleo=.6)
    for k in range(3): x = 127 + k * 183; L.chapa(fita([(x - 80, 106), (x - 78, 90), (x + 78, 90), (x + 80, 106)], [3, 3, 3]), "tinta", .7, 0)
    L.chapa(curva([(292, 220), (330, 220), (352, 262), (346, 276), (318, 262)]), "violeta", .25, .5, borra=4)
    contas(L, [(127 - 40, 390), (127, 376), (127 + 40, 388)] + [(268, 396), (420, 392), (466, 376), (510, 390)], 21, ["rosa", "azul", "ambar", "verde", "rosa", "verde", "azul"]); L.chapa([fita([(296, 398), (322, 386)], [3, 3]), fita([(366, 386), (392, 398)], [3, 3])], "tinta", .9, 0)
def c04(L): # a caixa de lâminas, cada uma com etiqueta
    L.corte(ret(38, 108, 544, 302, 14), "castanho", .85, 11, .5, alonga=(4, .7), ang=0, varia=.2); L.chapa([(62, 134), (558, 134), (558, 386), (62, 386)], "tinta", .5, .3)
    for k, (f, c) in enumerate(zip("cfcfcfc", ["verde", "rosa", "azul", "violeta", "rosa", "verde", "azul"])):
        x = 97 + k * 71; alto = 44 if k == 3 else 0; vidro(L, x, 250 - alto, 56, 236); L.clarao([(x - 28, 132 - alto), (x + 28, 132 - alto), (x + 28, 368 - alto), (x - 28, 368 - alto)], .82, 1); vidro(L, x, 250 - alto, 56, 236); ficha(L, x, 162 - alto, 50, 52, 0, "ambar", .4)
        L.chapa([fita([(x - 17, 150 + i * 11 - alto), (x + (16 if i < 2 else 4), 150 + i * 11 - alto)], [2.6, 2]) for i in range(3)], "tinta", .8, .8)
        if f == "c": caule(L, x, 276 - alto, 25, (c, "rosa" if c != "rosa" else "azul", "tinta"), 6, 1)
        else: folha(L, (x - 2, 340 - alto), (x + 4, 206 - alto), 44, c, 1, 5)
def c05(L): # metade em foco, metade borrada
    caule(L, 310, 224, 186, ("verde", "rosa", "violeta"), 11, .9); m = np.zeros((L.H, L.W), np.float32); m[:, :int(L.W * .5)] = 1; m = gaussian_filter(m, 3 * L.e); b = np.stack([gaussian_filter(L.od[..., i], 9 * L.e) for i in range(3)], -1); L.od = L.od * (1 - m[..., None]) + b * m[..., None]; L.linhas *= 1 - m
    L.chapa(fita([(310, 12), (310, 434)], [2.4, 2.4]), "tinta", .9, 0); L.chapa(fita([(310, 40), (380, 40)], [2.4, 2.4]), "tinta", .9, 0); L.chapa([(372, 32), (388, 40), (372, 48)], "tinta", .9, 0)
def c06(L): # duas versões do mesmo ramo, com um vão
    cs = ["rosa", "verde", "ambar", "azul", "rosa", "azul", "ambar", "verde", "rosa", "ambar"]
    L.corte(fita([(10, 118), (200, 106), (400, 118), (612, 106)], [40, 44, 40]), "violeta", .85, 9, .6, alonga=(2.2, .8), nucleo=.5); L.corte(fita([(10, 330), (120, 338), (258, 330)], [40, 44, 34]), "azul", .85, 9, .6, alonga=(2.2, .8), nucleo=.5); L.corte(fita([(376, 330), (480, 340), (612, 328)], [34, 44, 40]), "azul", .85, 9, .6, alonga=(2.2, .8), nucleo=.5)
    for k in range(10):
        x = 40 + k * 60; vao = k in (4, 5)
        L.corte(fita([(x, 132), (x, 196)], [24, 22]), cs[k], 1, 6, .6, nucleo=.4, apaga=.3)
        if not vao: L.corte(fita([(x, 252), (x, 316)], [22, 24]), "tinta" if k == 8 else cs[k], 1, 6, .6, nucleo=.4, apaga=.3); L.chapa(fita([(x, 206), (x, 242)], [4, 4]) if k != 8 else elipse(x, 224, 5, 5), "tinta", .8, 0)
    L.chapa([fita([(280 + i * 28, 326), (292 + i * 28, 326)], [5, 5]) for i in range(3)], "tinta", .7, 0)
def c07(L): # o gaveteiro do arquivo e a lâmina sem nome
    for j in range(3):
        for i in range(4):
            x, y = 24 + i * 146, 26 + j * 134; L.corte(ret(x, y, 134, 120, 8), "castanho" if (i + j) % 2 else "ambar", .8, 9, .45, alonga=(4, .7), varia=.22)
            if (i, j) != (2, 1): ficha(L, x + 67, y + 42, 74, 30, 0, "cinza", .7); L.chapa([fita([(x + 40, y + 38), (x + 90, y + 38)], [2.4, 2]), fita([(x + 40, y + 47), (x + 74, y + 47)], [2.4, 2])], "tinta", .8, .8)
            L.chapa(elipse(x + 67, y + 88, 9, 7), "tinta", 1.1, 0)
    cx, cy = 384, 222; L.clarao(elipse(cx, cy, 118, 118), 1, 1); L.corte(elipse(cx, cy, 112, 112), "rosa", .45, 16, .6, nucleo=.9); folha(L, (cx - 86, cy + 52), (cx + 84, cy - 52), 92, "verde", .95, 8)
    an = np.linspace(0, 2 * pi, 90, endpoint=False); fora = np.stack([cx + 126 * np.cos(an), cy + 126 * np.sin(an)], 1); L.corte(np.concatenate([fora, fora[:1], np.stack([cx + 110 * np.cos(an), cy + 110 * np.sin(an)], 1)[::-1], np.array([[cx + 110 * cos(an[-1]), cy + 110 * sin(an[-1])]])]), "tinta", .9, 5, .4, borda=.4); L.corte(fita([(cx + 88, cy + 92), (cx + 150, cy + 158), (cx + 206, cy + 214)], [22, 28, 30]), "tinta", 1, 6, .5)
def cola(L, f, x, y, e, humor="normal"):
    im = f(humor, 2); r = lambda a: zoom(a, (int(im.H * e) / im.H, int(im.W * e) / im.W), order=1); z, al, li = np.stack([r(im.od[..., i]) for i in range(3)], -1), r(im.alfa), r(im.linhas); h, w = al.shape; y0, x0 = int(y * L.e - h / 2), int(x * L.e - w / 2)
    a, b, c, d = max(0, -y0), min(h, L.H - y0), max(0, -x0), min(w, L.W - x0); z, al, li = z[a:b, c:d], al[a:b, c:d], li[a:b, c:d]; Y, X = slice(y0 + a, y0 + b), slice(x0 + c, x0 + d); L.od[Y, X] = L.od[Y, X] * (1 - al[..., None] * .96) + z; L.linhas[Y, X] = np.maximum(L.linhas[Y, X] * (1 - al), li); L.alfa[Y, X] = np.maximum(L.alfa[Y, X], al)
def c08(L): # a árvore dos parentes: o ornitorrinco e a equidna saem do mesmo galho
    from bichos import platypus, tato, equidna, lontra
    g = lambda p, l: L.corte(fita(p, l), "castanho", 1.0, 7, .6, alonga=(.8, 2.2), nucleo=.4, apaga=.6)
    g([(478, 226), (440, 290), (362, 352)], [15, 20, 26]); g([(216, 208), (232, 250), (266, 286)], [14, 16, 22]); g([(352, 164), (330, 230), (266, 286)], [14, 16, 22]); g([(266, 282), (320, 322), (352, 352)], [24, 28, 34]); g([(86, 226), (130, 330), (230, 400), (306, 412)], [14, 18, 24, 32]); g([(352, 346), (336, 380), (306, 412)], [32, 36, 44]); g([(306, 404), (308, 430), (306, 452)], [44, 50, 58])
    for x, y, r, c in ((82, 160, 74, "verde"), (214, 126, 78, "azul"), (362, 92, 80, "ambar"), (516, 154, 86, "rosa")): L.clarao(elipse(x, y, r, r), 1, 1); L.corte(elipse(x, y, r, r), c, .42, 12, .5, nucleo=.5, borda=1.3)
    cola(L, tato, 82, 166, .31); cola(L, platypus, 214, 128, .235); cola(L, equidna, 362, 88, .32); cola(L, lontra, 516, 156, .32); L.chapa([elipse(266, 286, 9, 9), elipse(352, 352, 9, 9), elipse(306, 412, 9, 9)], "tinta", 1.5, 0)
def c09(L): # o bico na água fria: pontos que acendem mais ou menos
    for j in range(4): y = 330 + j * 32; L.corte(fita([(-6 + 40 * k, y + (9 if k % 2 else -9)) for k in range(17)], [26, 26]), "azul", .5 + j * .08, 9, .6, alonga=(2.4, .8), borda=.7)
    L.corte(curva([(150, 92), (190, 44), (310, 30), (430, 44), (470, 92), (452, 150), (500, 220), (506, 284), (440, 330), (310, 344), (180, 330), (114, 284), (120, 220), (168, 150)]), "azul", .8, 11, .6, nucleo=.5, apaga=.6)
    R = np.random.default_rng(3)
    for j in range(6):
        for i in range(9):
            x, y = 166 + i * 36 + (j % 2) * 8, 92 + j * 40
            if (j < 3 and not 200 < x < 425) or not 142 < x < 486: continue
            v = R.random(); r = 7 + 7 * v; L.clarao(elipse(x, y, r + 2, r + 2), .8, .5); L.corte(elipse(x, y, r, r), "rosa" if v > .62 else "ambar" if v > .3 else "cinza", 1.2, 4, .5, borda=1)
def c10(L): # uma letra diferente e a etiqueta em dúvida
    helice(L, (20, 330), (600, 110), 62, 2.6, larg=17, marca=7, escada=6, fase=.35)
    x, y = 20 + 580 * 7.5 / 15, 330 - 220 * 7.5 / 15; an = np.linspace(0, 2 * pi, 80, endpoint=False); c = lambda r: np.stack([x + r * np.cos(an), y + r * np.sin(an)], 1); a, b = c(76), c(66); L.corte(np.concatenate([a, a[:1], b[:1], b[::-1]]), "tinta", .8, 5, .4, borda=.4)
    L.chapa(fita([(x + 50, y + 58), (420, 312), (452, 330)], [3, 3, 3]), "tinta", .8, .3); ficha(L, 500, 360, 150, 82, -5, "ambar", .5); L.chapa(elipse(442, 336, 6, 6), "tinta", 1, 0)
    L.chapa([fita([(484, 344), (488, 328), (504, 324), (516, 334), (512, 348), (500, 356), (499, 368)], [6, 6, 6]), elipse(499, 383, 4.5, 4.5)], "tinta", 1.2, .3)
def c11(L): # a família ligada pela raiz, e uma parte coberta porque não autorizou
    from bichos import lontra
    g = lambda p, l: L.corte(fita(p, l), "verde", .8, 6, .6, nucleo=.4)
    for a in ([(130, 330), (180, 392), (310, 404)], [(310, 290), (308, 360), (310, 404)], [(490, 330), (440, 392), (310, 404)]): g(a, [15, 13, 15])
    for x, y, r, c in ((130, 218, 112, "rosa"), (310, 170, 128, "azul"), (490, 218, 112, "ambar")): L.corte(elipse(x, y, r * .78, r), c, .5, 14, .6, nucleo=.7, apaga=.3)
    for x, y, e in ((130, 222, .33), (310, 176, .40), (490, 222, .33)): cola(L, lontra, x, y, e, "feliz")
    cort = [(404, 96), (578, 96), (578, 338), (404, 338)]; L.chapa(cort, "cinza", .2, .4, apaga=.88); L.corte(cort, "violeta", .6, 7, .6, alonga=(.6, 5), borda=.8, varia=.35, treme=.6); L.chapa(fita([(396, 94), (586, 94)], [9, 9]), "tinta", 1, .2)
def c12(L): # a exposição: a lâmina iluminada e quem veio ver
    from bichos import platypus, tato, equidna
    L.corte([(0, 380), (620, 366), (620, 446), (0, 446)], "castanho", .7, 11, .5, alonga=(4, .7), varia=.2)
    L.corte(ret(88, 30, 444, 270, 8), "tinta", .55, 6, .4, borda=.5); L.clarao([(106, 48), (516, 44), (520, 284), (104, 286)], 1, 1); L.corte([(106, 48), (516, 44), (520, 284), (104, 286)], "ambar", .16, 20, .3, borda=.5)
    cola(L, platypus, 312, 168, .53, "feliz"); cola(L, equidna, 484, 344, .46); cola(L, tato, 130, 352, .40, "feliz")
CENAS = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12]
def bolhas(L, n):
    """O defeito do material: bolha de ar presa sob a lamínula e um risco da navalha."""
    R = np.random.default_rng(n * 7); q = [(56, 44), (564, 44), (566, 402), (54, 402)][n % 4]
    for r, dx, dy in ((15, 0, 0), (7, 24, 6), (4, 8, 24)):
        x, y = q[0] + (dx if q[0] < 300 else -dx), q[1] + (dy if q[1] < 220 else -dy); an = np.linspace(0, 2 * pi, 40, endpoint=False); a = np.stack([x + r * np.cos(an), y + r * np.sin(an)], 1); b = np.stack([x + (r - 2.2) * np.cos(an), y + (r - 2.2) * np.sin(an)], 1); L.clarao(a, .8, .4); L.chapa(np.concatenate([a, a[:1], b[:1], b[::-1]]), "tinta", .7, 0)
def fazer(n, pasta):
    L = Lamina(W, H, 2, 100 + n); CENAS[n - 1](L); bolhas(L, n)
    for est in ("sem", "meio", "pronto"): L.fundo(est).resize((W * 2, H * 2)).save(f"{pasta}/cena-{n:02d}-{est}.webp", quality=80, method=5)
if __name__ == "__main__":
    from multiprocessing import Pool
    ns = [int(x) for x in sys.argv[2:]] or list(range(1, 13)); Pool(4).starmap(fazer, [(n, sys.argv[1]) for n in ns])
