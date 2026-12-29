"""Platypus.bio: o tecido. Cada figura é uma pilha de cortes finos corados, vistos com luz por baixo.
Um corte é uma forma cheia de células (Voronoi), com parede, núcleo, borda de células miúdas e corante irregular.
As cores se somam como corante de verdade: cada camada absorve luz (densidade óptica), e a imagem é exp(-soma).
Tudo tem semente fixa. Unidades do desenho: as do quadro; ESC multiplica para a resolução final."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter, distance_transform_edt, zoom, map_coordinates

# corantes: a cor que sobra quando a luz atravessa uma camada cheia
COR = {"rosa": (.90, .42, .60), "violeta": (.46, .33, .68), "azul": (.33, .56, .82), "verde": (.30, .66, .56), "ambar": (.93, .74, .42), "tinta": (.20, .15, .32), "castanho": (.66, .42, .36), "cinza": (.80, .80, .84)}
OD = {k: -np.log(np.array(v)) for k, v in COR.items()}

def ruido(h, w, passo, rng):
    g = rng.normal(size=(int(h / passo) + 3, int(w / passo) + 3))
    z = zoom(g, passo, order=3)[:h, :w]
    return z / (z.std() + 1e-9)

# ---------- formas ----------
def curva(pts, fechada=True, n=14):
    """Catmull-Rom centrípeta por todos os pontos."""
    P = [np.array(p[:2], float) for p in pts]; N = len(P); o = []
    for i in range(N if fechada else N - 1):
        p0, p1, p2, p3 = (P[(i - 1) % N], P[i], P[(i + 1) % N], P[(i + 2) % N]) if fechada else (P[max(0, i - 1)], P[i], P[i + 1], P[min(N - 1, i + 2)])
        for t in np.linspace(0, 1, n, endpoint=False):
            o.append(.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    if not fechada: o.append(P[-1])
    return np.array(o)
def fita(pts, larg, n=14):
    """Traço de largura variável: pts por onde passa, larg em cada ponto."""
    c = curva(pts, False, n); L = np.interp(np.linspace(0, 1, len(c)), np.linspace(0, 1, len(larg)), larg) / 2
    d = np.gradient(c, axis=0); d /= np.linalg.norm(d, axis=1)[:, None] + 1e-9; nrm = np.stack([-d[:, 1], d[:, 0]], 1)
    ponta = lambda k, s: [c[k] + L[k] * (math.cos(a) * s * d[k] + math.sin(a) * nrm[k]) for a in np.linspace(math.pi / 2, -math.pi / 2, 7)[1:-1]]
    return np.concatenate([c + nrm * L[:, None], np.array(ponta(-1, 1)), (c - nrm * L[:, None])[::-1], np.array(ponta(0, -1))[::-1]])
def elipse(cx, cy, rx, ry, ang=0, n=60):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False); a = math.radians(ang); x, y = rx * np.cos(t), ry * np.sin(t)
    return np.stack([cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)], 1)
def mexe(p, dx=0, dy=0, ang=0, esc=1, em=(0, 0), espelho=False):
    p = np.array(p, float) - em; p = p * ([-esc, esc] if espelho else [esc, esc]); a = math.radians(ang)
    return p @ np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]]) + em + [dx, dy]

class Lamina:
    def __init__(s, w, h, esc=2, semente=1):
        s.w, s.h, s.e = w, h, esc; s.W, s.H = int(w * esc), int(h * esc); s.rng = np.random.default_rng(semente)
        s.od = np.zeros((s.H, s.W, 3), np.float32); s.alfa = np.zeros((s.H, s.W), np.float32); s.linhas = np.zeros((s.H, s.W), np.float32); s.luz = np.zeros((s.H, s.W), np.float32)
        s.treme = [ruido(s.H, s.W, 26 * esc, s.rng) * .9 * esc + ruido(s.H, s.W, 7 * esc, s.rng) * .35 * esc for _ in "xy"]; s.manchas = 1 + .16 * ruido(s.H, s.W, 55 * esc, s.rng).clip(-2.5, 2.5).astype(np.float32)
    def mascara(s, forma, treme=1.0):
        formas = [np.asarray(f) * s.e for f in (forma if isinstance(forma, list) and np.ndim(forma[0]) == 2 else [forma])]; T = np.concatenate(formas); f = 5 * s.e; o = np.zeros((s.H, s.W), np.float32)
        x0, y0 = np.maximum(0, np.floor(T.min(0) - f)).astype(int); x1, y1 = np.minimum([s.W, s.H], np.ceil(T.max(0) + f)).astype(int)
        if x1 <= x0 or y1 <= y0: return o
        im = Image.new("L", (x1 - x0, y1 - y0), 0); d = ImageDraw.Draw(im)
        for g in formas: d.polygon([(p[0] - x0, p[1] - y0) for p in g], fill=255)
        m = gaussian_filter(np.asarray(im, np.float32) / 255, .5 * s.e)
        if treme:
            y, x = np.mgrid[0:y1 - y0, 0:x1 - x0]; m = map_coordinates(m, [y + s.treme[1][y0:y1, x0:x1] * treme, x + s.treme[0][y0:y1, x0:x1] * treme], order=1, mode="nearest")
        o[y0:y1, x0:x1] = np.clip((m - .5) * 3 + .5, 0, 1); return o
    def corte(s, forma, cor, dens=.8, cel=9, parede=.75, nucleo=.0, ncor="violeta", borda=1.0, alonga=(1, 1), ang=0, varia=.28, treme=1.0, fora=None, dentro=None, apaga=0.0, sombra=0.0, suave=0):
        """Uma camada de tecido. cel = tamanho da célula; alonga/ang = células compridas; borda = fileira de células miúdas na beira;
        fora/dentro = máscara que recorta; apaga = quanto some do que já estava embaixo (0 = transparente, 1 = tapa)."""
        m = s.mascara(forma, treme) if not isinstance(forma, np.ndarray) or forma.ndim == 2 and forma.shape[1] == 2 else forma
        if suave: m = gaussian_filter(m, suave * s.e)
        if fora is not None: m = m * (1 - fora)
        if dentro is not None: m = m * dentro
        ys, xs = np.where(m > .02)
        if not len(ys): return m
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; M = m[y0:y1, x0:x1]; h, w = M.shape; e = s.e; borda = 0 if suave else borda; rng = s.rng
        dist = distance_transform_edt(np.pad(M > .5, 1))[1:-1, 1:-1]; c = cel * e; fina = borda and cel > 4
        a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
        def vor(c, al):
            n = int(1.25 * (h + 4 * c) * (w + 4 * c) / (c * c * al[0] * al[1])) + 4; p = np.stack([rng.uniform(-2 * c, h + 2 * c, n), rng.uniform(-2 * c, w + 2 * c, n)], 1)
            u = lambda q: np.stack([(q[:, 1] * ca + q[:, 0] * sa) / al[0], (-q[:, 1] * sa + q[:, 0] * ca) / al[1]], 1)
            q = u(p)
            for _ in range(3): # afasta as sementes vizinhas: células parecidas, nunca iguais
                d, i = cKDTree(q).query(q, k=7); v = (q[:, None] - q[i[:, 1:]]) / (d[:, 1:, None] + 1e-6) * np.clip(c - d[:, 1:, None], 0, None); q = q + v.sum(1) * .22
            yy, xx = np.mgrid[0:h, 0:w]; oy, ox = s.treme[0][y0:y1, x0:x1], s.treme[1][y0:y1, x0:x1]; r = u(np.stack([(yy + oy * .8).ravel(), (xx + ox * .8).ravel()], 1))
            d, i = cKDTree(q).query(r, k=2); return (d[:, 1] - d[:, 0]).reshape(h, w), d[:, 0].reshape(h, w), i[:, 0].reshape(h, w), len(q)
        g, d0, idc, n = vor(c, alonga); esp = max(1.0, .085 * c); par = np.exp(-(g / esp) ** 2); tom = 1 + rng.normal(size=n).clip(-2, 2)[idc] * varia
        nuc = np.exp(-((d0 / (.20 * c)) ** 4)) * (rng.random(n) < .82)[idc] if nucleo else 0
        if fina:
            faixa = np.clip(1 - (dist - .55 * c) / (.18 * c), 0, 1); g2, d2, id2, n2 = vor(max(3.2 * e, .42 * c), (1, 1)); par2 = np.exp(-(g2 / max(1, esp * .6)) ** 2); tom2 = 1.25 + rng.normal(size=n2)[id2] * varia * .7
            par = par * (1 - faixa) + par2 * faixa; tom = tom * (1 - faixa) + tom2 * faixa; nuc = nuc * (1 - faixa) if nucleo else 0
        irre = s.manchas[y0:y1, x0:x1]; beira = np.exp(-(dist / (1.6 * e)) ** 2) * .55 * borda
        d = dens * (np.clip(tom, .35, 2) * irre * .62 + par * parede + beira)
        if sombra: d = d + dens * sombra * np.clip(1 - dist / (dist.max() + 1), 0, 1) ** 2
        O = s.od[y0:y1, x0:x1]
        if apaga: O *= (1 - M * apaga)[..., None]
        O += (d * M)[..., None] * OD[cor]
        if nucleo: O += (nuc * nucleo * M)[..., None] * OD[ncor]
        s.alfa[y0:y1, x0:x1] = np.maximum(s.alfa[y0:y1, x0:x1], M)
        s.linhas[y0:y1, x0:x1] = np.maximum(s.linhas[y0:y1, x0:x1] * (1 - M * .5), M * np.clip(par * .8 + beira * 1.6, 0, 1))
        return m
    def chapa(s, forma, cor, dens=1.0, treme=.4, apaga=0.0, borra=0, dentro=None):
        """Mancha lisa, sem célula: olho, corante escorrido, sombra."""
        m = s.mascara(forma, treme); m = gaussian_filter(m, borra * s.e) if borra else m
        if dentro is not None: m = m * dentro
        if apaga: s.od *= (1 - m * apaga)[..., None]
        s.od += (m * dens)[..., None] * OD[cor]; s.alfa = np.maximum(s.alfa, np.clip(m * min(1, dens * 1.4), 0, 1)); s.linhas = np.maximum(s.linhas * (1 - m * apaga), m * min(1, dens) * .5); return m
    def clarao(s, forma, forca=1.0, borra=.6):
        m = gaussian_filter(s.mascara(forma, 0), borra * s.e); s.od *= (1 - m * forca)[..., None]; s.alfa = np.maximum(s.alfa, m)
    def grao(s, forma, cor, n, r=(1, 2.4), dens=1.1):
        """Grãos soltos dentro de uma forma (pólen, grânulos)."""
        m = s.mascara(forma, 0) > .5; ys, xs = np.where(m)
        if not len(ys): return
        k = s.rng.integers(0, len(ys), n); fs = [elipse(xs[i] / s.e, ys[i] / s.e, *(s.rng.uniform(*r, 2)), n=14) for i in k]; s.chapa(fs, cor, dens, 0)
    # ---------- saída ----------
    def cor(s, corante=1.0, fundo=(1, 1, 1)): return np.exp(-s.od * corante) * np.array(fundo, np.float32)
    def solta(s, corante=1.0):
        """Figura sem fundo (RGBA): o vidro aparece por trás. A transparência segue a densidade, com um mínimo para ler sobre qualquer cor clara."""
        c = s.cor(corante); a = np.clip(s.alfa * 1.0, 0, 1); return Image.fromarray((np.dstack([c, a]) * 255).clip(0, 255).astype(np.uint8), "RGBA")
    def fundo(s, estado="pronto", papel=(.985, .975, .985)):
        """A imagem com o vidro. sem = sem corante (só contornos de luz); meio = um corante só; pronto = todos."""
        yy, xx = np.mgrid[0:s.H, 0:s.W]; r = np.hypot((xx - s.W / 2) / s.W, (yy - s.H / 2) / s.H); luz = (1.02 - .22 * r ** 2)[..., None]
        P = np.array(papel, np.float32)
        if estado == "pronto": im = s.cor(1.0) * P * luz
        elif estado == "meio":
            t = s.od.mean(-1); im = np.exp(-(t[..., None] * .62) * OD["violeta"] / OD["violeta"].mean()) * P * luz
        else:
            t = gaussian_filter(s.od.mean(-1), .6 * s.e); g = np.gradient(t); rel = np.clip((g[0] + g[1]) * 1.8 * s.e, -.2, .2); im = (P * .955 - rel[..., None] - (s.linhas * .24)[..., None]) * luz
        return Image.fromarray((im * 255).clip(0, 255).astype(np.uint8), "RGB")
