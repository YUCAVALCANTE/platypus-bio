"""Platypus.bio: os bichos. Ornitorrinco (Ornithorhynchus anatinus), equidna (Tachyglossus aculeatus), girino e lontra-neotropical
(Lontra longicaudis), todos em cortes corados. Quem desenha é tecido.py."""
from tecido import *

def leque(cx, cy, r, a0, a1, dedos, fundo=.86):
    """Pata com membrana: o contorno avança em cada dedo e recua entre eles."""
    m = lambda g: (cx + r * .45 * math.cos(math.radians(g)), cy + r * .45 * math.sin(math.radians(g))); p = [(cx, cy), m(a0)]
    for i in range(dedos * 2 - 1):
        a = math.radians(a0 + (a1 - a0) * i / (dedos * 2 - 2)); k = r if i % 2 == 0 else r * fundo; p.append((cx + k * math.cos(a), cy + k * math.sin(a)))
    p.append(m(a1)); return curva(p, True, 8)
def pata(L, cx, cy, r, a0, a1, dedos=5, cor="azul", dens=.55, unha=True):
    L.corte(leque(cx, cy, r, a0, a1, dedos), cor, dens, 6.5, .6, nucleo=.5, borda=.8, apaga=.6)
    for i in range(dedos):
        a = math.radians(a0 + (a1 - a0) * i / (dedos - 1)); q = lambda k: (cx + k * r * math.cos(a), cy + k * r * math.sin(a))
        L.corte(fita([q(.2), q(.55), q(.9)], [r * .1, r * .13, r * .08]), "violeta", .42, 4.5, .5, borda=.4)
        if unha: L.chapa(fita([q(.86), q(1.1)], [r * .085, r * .02]), "tinta", .9, .1)

def olho(L, x, y, r, humor="normal", olha=(.18, -.1), pele="castanho", mancha=True, ang=0):
    if mancha: L.clarao(elipse(x + r * .2, y + r * .9, r * 1.5, r * .8, ang), .62, r * .16)
    if humor == "pisca": L.chapa(fita([(x - r, y), (x, y + r * .42), (x + r, y)], [r * .2, r * .42, r * .2]), "tinta", 1.7, .1); return
    if humor == "feliz": L.chapa(fita([(x - r * 1.05, y + r * .35), (x, y - r * .6), (x + r * 1.05, y + r * .35)], [r * .22, r * .5, r * .22]), "tinta", 1.7, .1); return
    L.clarao(elipse(x, y, r * 1.12, r * 1.12), .9, .5); L.chapa(elipse(x, y, r * 1.05, r * 1.05), "castanho", 1.3, 0); L.chapa(elipse(x + olha[0] * r, y + olha[1] * r, r * .74, r * .74), "tinta", 2.6, 0, borra=.25)
    L.clarao(elipse(x + r * .3, y - r * .38, r * .27, r * .27), 1, .15); L.clarao(elipse(x - r * .3, y + r * .4, r * .13, r * .13), .8, .15)
    if humor == "preocupa": L.chapa(fita([(x - r * 1.3, y - r * 1.0), (x, y - r * 1.35), (x + r * 1.2, y - r * 1.75)] if ang >= 0 else [(x - r * 1.2, y - r * 1.75), (x, y - r * 1.35), (x + r * 1.3, y - r * 1.0)], [r * .1, r * .3, r * .12]), "tinta", 1.3, .1)

def platypus(humor="normal", esc=2, mao=True):
    """Em três quartos, andando para a direita: corpo baixo que continua na cabeça, coxa de trás, braços curtos e bico chato de colher.
    humor: normal, pisca, explica (braço erguido), feliz (bico aberto, braço no alto), preocupa (cabeça baixa, pata no peito)."""
    L = Lamina(620, 443, esc, 11); pelo = dict(alonga=(2.4, .8), nucleo=.5, parede=.55)
    ang, desce = {"feliz": (-9, -4), "preocupa": (9, 12), "explica": (-3, -2)}.get(humor, (0, 0)); h = lambda p: mexe(p, -8, desce, ang, 1.15, em=(392, 200))
    def braco(p, l, pt, r, a0, a1): L.corte(fita(p, l), "castanho", .98, 8, ang=70, apaga=.85, **pelo); pata(L, *pt, r, a0, a1, 5)
    # cauda larga e chata, de pelo grosso
    cauda = curva([(170, 262), (132, 222), (84, 204), (34, 214), (12, 248), (24, 286), (72, 310), (130, 306), (172, 296)])
    L.corte(cauda, "castanho", 1.0, 11, ang=6, **pelo); L.corte(cauda, "violeta", .45, 9, .8, alonga=(2, .7), ang=28, suave=9, dentro=L.mascara(mexe(cauda, 0, 0, esc=.86, em=(90, 258))))
    # patas do lado de lá
    braco([(244, 296), (258, 322), (264, 334)], [54, 42, 30], (264, 334), 42, 140, 24)
    braco([(404, 268), (426, 306), (432, 328)], [62, 46, 32], (432, 328), 48, 112, -6)
    # corpo e cabeça numa peça só
    cab = [tuple(q) for q in h([(352, 138), (384, 108), (426, 94), (468, 98), (494, 124), (498, 164), (482, 200), (452, 226), (420, 240)])]
    corpo = curva([(140, 268), (164, 212), (222, 168), (292, 148)] + cab + [(410, 282), (366, 320), (300, 336), (222, 336), (160, 316)])
    L.corte(corpo, "castanho", 1.05, 9.5, ang=-10, apaga=.92, **pelo); dc = L.mascara(corpo)
    L.corte(curva([(190, 316), (260, 296), (340, 292), (420, 262), (430, 320), (330, 352), (200, 350)]), "ambar", .75, 11, .5, nucleo=.4, suave=13, dentro=dc)
    L.corte(curva([(140, 246), (196, 176), (290, 136), (360, 124)] + [tuple(q) for q in h([(420, 84), (486, 100), (470, 132), (400, 140)])] + [(330, 178), (250, 200), (180, 250)]), "violeta", .6, 8, .7, alonga=(2.6, .8), ang=-20, suave=14, dentro=dc)
    # coxa e pata de trás
    coxa = curva([(158, 286), (176, 252), (214, 242), (248, 264), (254, 302), (232, 336), (192, 344), (164, 324)])
    L.corte(coxa, "castanho", 1.0, 9, ang=48, apaga=.8, **pelo); L.corte(curva([(166, 270), (200, 244), (244, 262), (226, 280), (190, 282)]), "violeta", .4, 8, .6, suave=8, dentro=L.mascara(coxa))
    L.corte(fita([(196, 326), (186, 336), (180, 344)], [52, 38, 30]), "castanho", 1.0, 7, ang=80, apaga=.85, **pelo); pata(L, 178, 342, 56, 172, 56, 5)
    # bico: escudo que nasce na testa e ponta larga e chata
    if humor == "feliz": # maxila de baixo, com a língua dentro
        L.corte(h(curva([(446, 216), (500, 232), (556, 232), (572, 238), (556, 262), (520, 274), (480, 264), (454, 244)])), "azul", 1.15, 6, .7, nucleo=.4, apaga=.97); L.corte(h(curva([(456, 218), (500, 232), (552, 234), (548, 250), (518, 260), (484, 252), (462, 238)])), "rosa", 1.25, 5, .6, apaga=.9)
    bico = h(curva([(450, 142), (470, 128), (490, 134), (510, 154), (540, 172), (572, 192), (588, 214), (580, 234), (548, 243), (510, 240), (474, 230), (448, 214), (436, 190), (438, 162)])); L.corte(bico, "azul", .95, 7, .7, nucleo=.5, ncor="tinta", apaga=.97, borda=1.1); db = L.mascara(bico)
    L.corte(h(curva([(440, 206), (480, 214), (530, 220), (590, 214), (584, 244), (520, 250), (450, 236)])), "violeta", .7, 5, .5, nucleo=.5, suave=8, dentro=db)
    L.clarao(h(curva([(482, 152), (506, 168), (540, 186), (560, 196), (534, 194), (500, 180)])), .34, 7)
    L.chapa(h(fita([(446, 152), (464, 160), (482, 158), (496, 148)], [2, 4, 4, 2])), "violeta", .5, .3, borra=2.5)
    for x, y in ((552, 200), (536, 210)): L.chapa(h(elipse(x, y, 5, 3, 24)), "tinta", 1.8, .1)
    for k in range(4): # fileiras de poros que sentem eletricidade
        L.chapa([h(elipse(466 + i * 12.5 + k * 3, 184 + k * 11 + i * (2.2 - .5 * k), 1.5, 1.5, n=10)) for i in range(8 - k)], "tinta", .8, 0, dentro=db)
    L.chapa(h(fita([(440, 206), (462, 226), (504, 234), (548, 234), (578, 224), (588, 210)] if humor != "preocupa" else [(446, 218), (470, 224), (508, 229), (548, 233), (574, 236), (584, 232)], [1.5, 3.2, 3.4, 3.4, 3, 1.5])), "tinta", 1.0, .1)
    lado = 1 if humor == 'preocupa' else -1; ox, oy = h([(430, 146)])[0]; fx, fy = h([(474, 122)])[0]
    olho(L, ox, oy, 12.5, humor if humor != "explica" else "normal", olha=(.25, -.05), ang=lado); olho(L, fx, fy, 8.5, humor if humor != "explica" else "normal", olha=(.25, -.05), mancha=False, ang=lado)
    # braço do lado de cá
    if humor == "explica": braco([(356, 262), (384, 312), (440, 318), (478, 300)], [74, 52, 38, 28], (478, 300), 52, 34, -84)
    elif humor == "feliz" and mao: braco([(356, 262), (384, 316), (446, 326), (490, 318)], [74, 52, 38, 28], (490, 318), 52, 50, -62)
    elif humor == "preocupa": braco([(356, 262), (354, 304), (356, 334)], [74, 54, 34], (356, 336), 56, 116, -8)
    else: braco([(356, 262), (352, 304), (350, 334)], [74, 54, 34], (350, 336), 56, 116, -8)
    return L
def equidna(humor="normal", esc=2):
    L = Lamina(440, 400, esc, 23); pelo = dict(alonga=(2.2, .8), nucleo=.5, parede=.55); R = np.random.default_rng(5)
    def garras(x, y):
        L.corte(fita([(x + 6, y - 44), (x, y - 10), (x + 4, y + 6)], [46, 40, 34]), "castanho", 1.0, 7, ang=80, apaga=.6, **pelo)
        for i, d in enumerate((-20, -9, 3, 15, 25)): L.corte(fita([(x + d * .7, y), (x + d, y + 12), (x + d + 5, y + 27)], [9, 8, 1.5]), "ambar" if i % 5 else "ambar", 1.2, 4, .4, borda=.6, apaga=.7); L.corte(fita([(x + d, y + 10), (x + d + 5, y + 27)], [7, 1.5]), "tinta", .45, 4, .3)
    garras(142, 346); garras(272, 348)
    dorso = curva([(66, 292), (72, 214), (112, 146), (184, 112), (258, 122), (306, 170), (318, 240), (300, 316), (224, 348), (124, 342)])
    L.corte(dorso, "castanho", 1.1, 8, ang=-30, apaga=.85, **pelo); L.corte(dorso, "violeta", .6, 7, .6, alonga=(2.4, .8), ang=-50)
    # espinhos em fileiras desencontradas, deitados para trás; os de trás primeiro
    base = [(cx + R.uniform(-4, 4), cy + R.uniform(-4, 4)) for f in range(10) for k in range(17) for t in [k / 16] for a in [math.radians(176 + 150 * (t + (f % 2) * .035))] for r in [1 - f * .1] for cx, cy in [(196 + 122 * r * math.cos(a), 268 + 148 * r * math.sin(a) + f * 3)] if cy < 300]
    for x, y in base:
        a = math.atan2(y - 330, x - 250) * .6 + math.radians(-150) * .4 if math.atan2(y - 330, x - 250) < 0 else math.radians(-172); a += R.uniform(-.13, .13); e = R.uniform(40, 54); q = lambda k, g=0: (x + e * k * math.cos(a) + g * math.sin(a), y + e * k * math.sin(a) - g * math.cos(a)); g = R.uniform(-4, 4)
        L.corte(fita([q(0), q(.5, g), q(1)], [8, 7, 1.2]), "ambar", .95, 5, .5, alonga=(2.2, .7), ang=math.degrees(a), borda=.7, apaga=.8, varia=.2)
        L.chapa(fita([q(.62, g * .95), q(.82, g * .6), q(1.02)], [6.2, 4.4, 1]), "tinta", .95, .2, borra=.5)
    # cabeça pequena e focinho em tubo
    cab = curva([(238, 236), (262, 196), (306, 184), (344, 200), (366, 226), (396, 240), (428, 258), (434, 270), (424, 277), (388, 270), (356, 272), (318, 290), (266, 290)])
    L.corte(cab, "castanho", 1.05, 7.5, ang=15, apaga=.93, **pelo); dc = L.mascara(cab)
    L.corte(curva([(340, 190), (440, 230), (450, 290), (360, 300), (334, 250)]), "azul", 1.0, 5, .6, nucleo=.6, suave=9, dentro=dc); L.corte(curva([(240, 180), (330, 170), (330, 214), (250, 240)]), "violeta", .5, 7, .6, suave=9, dentro=dc)
    L.chapa(elipse(424, 260, 4, 2.6, 30), "tinta", 1.7, .1); L.chapa(fita([(434, 271), (408, 273), (380, 268)] if humor != "preocupa" else [(434, 271), (408, 270), (384, 276)], [1, 2.6, 1]), "tinta", 1, .1)
    olho(L, 322, 222, 10, humor, olha=(.25, 0))
    return L

def tato(humor="normal", esc=2):
    L = Lamina(440, 300, esc, 31)
    # cauda: nadadeira transparente e músculo em gomos
    L.corte(curva([(238, 96), (180, 74), (104, 84), (40, 130), (8, 176), (60, 188), (130, 200), (196, 214), (244, 190)]), "verde", .42, 10, .7, nucleo=.35, borda=.9)
    musc = curva([(250, 122), (180, 128), (100, 148), (22, 175), (104, 172), (180, 172), (250, 178)]); corpo = curva([(208, 150), (232, 86), (296, 54), (364, 66), (412, 114), (418, 172), (384, 226), (316, 246), (246, 224)]); fc = L.mascara(corpo); L.corte(musc, "rosa", .7, 8, .5, alonga=(1.7, .8), nucleo=.4, apaga=.4, fora=fc); dm = L.mascara(musc) * (1 - fc)
    for x in range(60, 236, 17): t = (x - 20) / 215; L.chapa(fita([(x + 9 * t, 174 - 52 * t), (x - 9 * t, 163 - 14 * t), (x + 9 * t, 172 + 6 * t)], [2.2, 2.2, 2.2]), "tinta", .55, .1, dentro=dm)
    corpo = curva([(208, 150), (232, 86), (296, 54), (364, 66), (412, 114), (418, 172), (384, 226), (316, 246), (246, 224)])
    L.corte(corpo, "verde", .85, 11, .7, nucleo=.6, apaga=.55, sombra=.1); dc = L.mascara(corpo)
    L.corte(curva([(220, 110), (290, 40), (390, 50), (430, 110), (360, 104), (280, 112)]), "tinta", .28, 8, .6, suave=12, dentro=dc)
    # intestino enrolado, que aparece por dentro
    esp = [(300 + (8 + 5.6 * t) * math.cos(t * 1.15), 190 + (5 + 3.7 * t) * math.sin(t * 1.15)) for t in np.arange(0, 11.6, .5)]
    L.corte(fita(esp, [9] * 6, 6), "ambar", 1.1, 4.5, .6, nucleo=.5, apaga=.75, borda=1.1); L.corte(fita(esp, [9] * 6, 6), "rosa", .4, 5, .4, borda=.2)
    # perninhas de trás nascendo
    for d in (0, 16): L.corte(fita([(238 - d, 212 + d * .1), (222 - d, 238), (240 - d, 256), (228 - d, 272)], [20, 15, 11, 9]), "verde", .9, 6, .6, nucleo=.6, apaga=.5)
    olho(L, 368, 118, 19, humor, olha=(.2, 0), mancha=False)
    b = {"feliz": [(356, 176), (382, 190), (406, 172)], "preocupa": [(362, 186), (384, 176), (404, 184)]}.get(humor, [(360, 178), (384, 185), (406, 174)]); L.chapa(fita(b, [2, 4, 2]), "tinta", 1.4, .1); L.chapa(elipse(404, 146, 2.6, 2), "tinta", 1.4, 0)
    return L

def lontra(humor="normal", esc=2):
    L = Lamina(380, 476, esc, 47); pelo = dict(alonga=(.8, 2.3), nucleo=.5, parede=.55)
    corpo = curva([(122, 200), (190, 182), (258, 204), (280, 280), (286, 360), (262, 424), (190, 440), (116, 426), (92, 358), (100, 276)])
    L.corte(fita([(236, 396), (290, 424), (342, 408), (366, 352)], [66, 52, 34, 10]), "castanho", 1.05, 9, .55, alonga=(2.3, .8), ang=-20, nucleo=.5, fora=L.mascara(corpo))
    L.corte(corpo, "castanho", 1.1, 9, ang=4, apaga=.6, **pelo); dc = L.mascara(corpo)
    L.corte(curva([(70, 180), (130, 190), (120, 330), (110, 440), (60, 440)]), "violeta", .6, 8, .6, suave=15, dentro=dc); L.corte(curva([(310, 180), (252, 200), (266, 330), (270, 440), (330, 440)]), "violeta", .6, 8, .6, suave=15, dentro=dc)
    pt = curva([(142, 176), (190, 196), (238, 176), (244, 260), (234, 350), (190, 380), (146, 350), (136, 260)]); L.clarao(pt, .78, 9); L.corte(pt, "ambar", .55, 9, .55, suave=10, dentro=dc, **{k: v for k, v in pelo.items() if k != "parede"})
    for x, a0, a1 in ((132, 150, 60), (248, 120, 30)): pata(L, x, 424, 40, a0, a1, 5, "violeta", .75, False)
    for m in (0, 1):
        f = lambda p: [(380 - x if m else x, y) for x, y in p]; L.corte(fita(f([(116, 236), (112, 292), (150, 322)]), [46, 40, 28]), "castanho", 1.1, 8, apaga=.85, **pelo); pata(L, 380 - 156 if m else 156, 320, 32, 100 if m else -20, 200 if m else 80, 5, "violeta", .75, False)
    # cabeça larga e achatada, orelha pequena, focinho largo
    for x in (106, 274): L.corte(elipse(x, 92, 17, 16), "castanho", 1.1, 5, .6, nucleo=.4); L.corte(elipse(x, 95, 9, 9), "rosa", .8, 4, .5)
    cab = curva([(92, 128), (104, 82), (146, 52), (190, 45), (234, 52), (276, 82), (288, 128), (276, 178), (236, 206), (190, 214), (144, 206), (104, 178)])
    L.corte(cab, "castanho", 1.1, 8, ang=0, apaga=.92, **pelo); dk = L.mascara(cab); L.corte(curva([(100, 90), (150, 36), (230, 36), (280, 90), (236, 104), (190, 96), (144, 104)]), "violeta", .6, 7, .6, suave=12, dentro=dk)
    foc = curva([(190, 130), (228, 136), (256, 158), (250, 190), (218, 206), (190, 202), (162, 206), (130, 190), (124, 158), (152, 136)]); L.clarao(foc, .72, 5); L.corte(foc, "ambar", .5, 6.5, .55, nucleo=.4, suave=5, dentro=dk)
    L.corte(curva([(190, 124), (210, 126), (216, 138), (204, 152), (190, 158), (176, 152), (164, 138), (170, 126)]), "tinta", 1.0, 4, .5, apaga=.7)
    b = {"feliz": .9, "preocupa": -.5}.get(humor, .55); L.chapa([fita([(190, 156), (190, 172)], [3, 3]), fita([(190, 172), (170, 172 + 12 * b), (148, 174)], [3, 3.4, 1.4]), fita([(190, 172), (210, 172 + 12 * b), (232, 174)], [3, 3.4, 1.4])], "tinta", 1.2, .1)
    L.chapa([fita([(x, y), (x + s * 40, y + d * .4), (x + s * 74, y + d)], [2, 1.5, .7]) for s, x in ((-1, 146), (1, 234)) for y, d in ((166, -8), (174, 4), (182, 18))], "tinta", .85, 0); L.chapa([elipse(x + s * i * 9, 164 + j * 9, 1.6, 1.6, n=8) for s, x in ((-1, 160), (1, 220)) for i in range(3) for j in range(3)], "tinta", .9, 0)
    olho(L, 142, 116, 12, humor, ang=1); olho(L, 238, 116, 12, humor, ang=-1)
    return L
TODOS = {"platypus": platypus, "equidna": equidna, "tato": tato, "lontra": lontra}
if __name__ == "__main__":
    import sys
    for n in sys.argv[1].split(","):
        for h in sys.argv[2:] or ["normal"]:
            im = TODOS[n](h).solta(); f = Image.new("RGB", im.size, (246, 243, 248)); f.paste(im, (0, 0), im); f.save(f"/home/user/arte/b-{n}-{h}.png")
