"""Giz: desenha com giz em lousa. Cada traço é uma máscara filtrada pelo grão da ardósia (o giz só pega no alto do grão), com pressão,
pó em volta e a possibilidade de apagar deixando fantasma. As formas são curvas suaves por pontos; nada vem de fora."""
import numpy as np, cv2, math
from PIL import Image

BRANCO, PRETO = '#f4f1e6', '#0f1a19'
AMARELO, AZUL, CORAL, VERDE, OCRE, CINZA = '#f6d365', '#8cc4e8', '#f2917a', '#9fd3a2', '#c99a5b', '#8fa3a3'
def rgb(c):
    if isinstance(c, str): c = c.lstrip('#'); return np.array([int(c[i:i + 2], 16) for i in (0, 2, 4)], np.float32) / 255
    return np.array(c, np.float32)

def curva(pts, fecha=False, passo=2.0):
    """spline de Catmull-Rom pelos pontos; um ponto repetido vira quina"""
    p = np.array(pts, float)
    if len(p) < 3 and not fecha: 
        n = max(2, int(np.hypot(*(p[-1] - p[0])) / passo)); return np.linspace(p[0], p[-1], n)
    q = np.vstack([p[-1], p, p[0], p[1]]) if fecha else np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    for i in range(1, len(q) - 2):
        a, b, c, d = q[i - 1:i + 3]; L = np.hypot(*(c - b))
        if L < .01: continue
        t = np.linspace(0, 1, max(2, int(L / passo)), endpoint=False)[:, None]
        m1, m2 = (c - a) / 2, (d - b) / 2
        for m in (m1, m2):
            k = np.hypot(*m)
            if k > L * 1.2: m *= L * 1.2 / k
        out.append((2 * t**3 - 3 * t**2 + 1) * b + (t**3 - 2 * t**2 + t) * m1 + (-2 * t**3 + 3 * t**2) * c + (t**3 - t**2) * m2)
    r = np.vstack(out)
    return np.vstack([r, r[:1] if fecha else p[-1:]])

def uniforme(n):
    o = np.empty(n.size, np.float32); o[np.argsort(n.ravel())] = np.linspace(0, 1, n.size, dtype=np.float32); return o.reshape(n.shape)

class Lousa:
    def __init__(s, w, h, e=2, sem=7):
        s.w, s.h, s.e = w, h, e; s.W, s.H = int(w * e), int(h * e); s.r = np.random.default_rng(sem)
        s.c = np.zeros((s.H, s.W, 3), np.float32); s.a = np.zeros((s.H, s.W), np.float32)
        r = np.random.default_rng(99); g = lambda k: cv2.GaussianBlur(r.standard_normal((s.H, s.W)).astype(np.float32), (0, 0), k)
        n = lambda x: x / x.std()
        s.G = uniforme(n(g(.55 * e)) + .75 * n(g(1.3 * e)) + .3 * n(g(5 * e))); s.B = n(g(24 * e)); s.T = (1., 0., 0., 1., 0., 0.); s.dy = 0
    # transformação simples para girar ou mover um grupo: s.gira(graus, cx, cy)
    def gira(s, g=0, cx=0, cy=0, dx=0, dy=0, k=1):
        c, n = math.cos(math.radians(g)) * k, math.sin(math.radians(g)) * k
        s.T = (c, -n, n, c, cx - c * cx + n * cy + dx, cy - n * cx - c * cy + dy)
    def _t(s, p):
        a, b, c, d, x, y = s.T; p = np.asarray(p, float); return np.stack([a * p[:, 0] + b * p[:, 1] + x, c * p[:, 0] + d * p[:, 1] + y + s.dy], 1)
    def _poe(s, al, cor):
        al = np.clip(al, 0, 1); s.c = s.c * (1 - al[..., None]) + rgb(cor) * al[..., None]; s.a = s.a * (1 - al) + al
    def mask(s, pts, solto=False):
        m = np.zeros((s.H, s.W), np.uint8); p = pts if solto else curva(pts, True)
        cv2.fillPoly(m, [np.round(s._t(p) * s.e * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m.astype(np.float32) / 255
    def _riscos(s, linhas):
        m = np.zeros((s.H, s.W), np.uint8)
        for p, w in linhas:
            q = np.round(s._t(p) * s.e * 16).astype(np.int32)
            for i in range(len(q) - 1):
                cv2.line(m, tuple(map(int, q[i])), tuple(map(int, q[i + 1])), 255, max(1, int(round((w[i] if hasattr(w, '__len__') else w) * s.e))), cv2.LINE_AA, 4)
        return m.astype(np.float32) / 255
    def _giz(s, m, p):  # o giz pega onde o grão é alto; a borda do traço falha mais
        b = cv2.GaussianBlur(m, (0, 0), .7 * s.e); return m * np.clip((p + .35 * (b - .75) - s.G) / .22 + .5, 0, 1)
    def linha(s, pts, w=5, cor=BRANCO, p=.78, fecha=False, traco=None, treme=.9, ponta=True, po=.10, reto=False, mask=None):
        q = np.array(pts, float) if reto else curva(pts, fecha)
        if reto and fecha: q = np.vstack([q, q[:1]])
        if reto: q = np.vstack([np.linspace(a, b, max(2, int(np.hypot(*(b - a)) / 4)), endpoint=False) for a, b in zip(q[:-1], q[1:])] + [q[-1:]])
        n = len(q); t = np.arange(n); f = s.r.uniform(0, 9, 4)
        q = q + treme * np.stack([np.sin(t / 7 + f[0]) + .6 * np.sin(t / 17 + f[1]), np.cos(t / 9 + f[2]) + .6 * np.sin(t / 21 + f[3])], 1) * .55
        ww = w * (1 + .16 * np.sin(t / 11 + f[1]) + .10 * np.sin(t / 4.3 + f[2]))
        if ponta and not fecha: k = np.minimum(t, n - 1 - t) / max(1, min(9, n / 4)); ww = ww * np.clip(.45 + .55 * k, 0, 1)
        if traco:
            d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; on = (d % sum(traco)) < traco[0]; ls = []; i = 0
            while i < n:
                j = i
                while j < n and on[j]: j += 1
                if j - i > 1: ls.append((q[i:j], ww[i:j]))
                i = j + 1
        else: ls = [(q, ww)]
        m = s._riscos(ls)
        if mask is not None: m = m * mask
        if po: s._poe(cv2.GaussianBlur(m, (0, 0), 3.2 * s.e) * po * (.6 + .4 * s.G), cor)
        s._poe(s._giz(m, p), cor)
    def esfrega(s, pts, cor, op=.5, ang=20, borda=3, solto=False, mask=None):
        """giz deitado e espalhado com o dedo: cor macia, faixas na direção da mão"""
        m = s.mask(pts, solto) if pts is not None else mask; m = cv2.GaussianBlur(m, (0, 0), borda * s.e)
        s._poe(m * op * np.clip(.86 + .10 * s._faixas(ang, 5) + .09 * s.B, .3, 1.15) * (.82 + .3 * s.G), cor)
    def _faixas(s, ang, larg=3, sem=5):
        L = int(math.hypot(s.W, s.H)) + 4; r = np.random.default_rng(sem); n = cv2.GaussianBlur(r.standard_normal((L, L)).astype(np.float32), (0, 0), sigmaX=38 * s.e, sigmaY=larg * s.e * .5); n /= n.std()
        M = cv2.getRotationMatrix2D((L / 2, L / 2), -ang, 1); return cv2.warpAffine(n, M, (L, L), borderMode=cv2.BORDER_REFLECT)[(L - s.H) // 2:(L - s.H) // 2 + s.H, (L - s.W) // 2:(L - s.W) // 2 + s.W]
    def lado(s, pts, cor, p=.55, ang=-35, op=1, solto=False, mask=None):
        """o lado do giz arrastado: pega só no grão, com faixas"""
        m = s.mask(pts, solto) if pts is not None else mask
        s._poe(m * op * np.clip((p + .13 * s._faixas(ang, 4) - s.G) / .3 + .5, 0, 1), cor)
    def solido(s, pts, cor, op=1, borda=.6, solto=False, mask=None):
        m = s.mask(pts, solto) if pts is not None else mask; s._poe(cv2.GaussianBlur(m, (0, 0), borda * s.e) * op, cor)
    def apaga(s, pts, k=.94, borda=1.5, solto=False, mask=None):
        m = s.mask(pts, solto) if pts is not None else mask; m = 1 - k * cv2.GaussianBlur(m, (0, 0), borda * s.e); s.c *= m[..., None]; s.a *= m
    def pelo(s, pts, campo, n, comp, w, cor, p=.7, var=.35, curvo=.25, mask=None, dentro=None, solto=False):
        """n fios curtos e afinados dentro da forma; campo(x, y) = direção em graus (0 = direita, 90 = para baixo)"""
        q = pts if solto else curva(pts, True); a, b = q.min(0), q.max(0); poly = q.astype(np.float32); ls = []; k = 0
        while len(ls) < n and k < n * 12:
            k += 1; x, y = s.r.uniform(a, b)
            if cv2.pointPolygonTest(poly, (float(x), float(y)), False) < 0: continue
            g = math.radians(campo(x, y) + s.r.normal(0, 9)); L = comp * s.r.uniform(1 - var, 1 + var); cv = s.r.normal(0, curvo); t = np.linspace(0, 1, 7)
            an = g + cv * t; d = L / 6; xs = x + np.r_[0, np.cumsum(np.cos(an[:-1]) * d)]; ys = y + np.r_[0, np.cumsum(np.sin(an[:-1]) * d)]
            ls.append((np.stack([xs, ys], 1), w * s.r.uniform(.7, 1.2) * (1 - t) ** .6 + .3))
        m = s._riscos(ls)
        if dentro is not None: m = m * dentro
        s._poe(s._giz(m, p), cor)
    def rgba(s):
        a = np.clip(s.a, 0, 1); c = s.c / np.maximum(a, 1e-3)[..., None]
        return Image.fromarray((np.dstack([c, a]).clip(0, 1) * 255 + .5).astype(np.uint8), 'RGBA')
    def salva(s, nome, larg=None, q=86, corta=False, margem=6):
        im = s.rgba()
        if corta:
            x0, y0, x1, y1 = im.getchannel('A').point(lambda v: 255 if v > 14 else 0).getbbox(); m = margem * s.e; im = im.crop((max(0, x0 - m), max(0, y0 - m), min(im.width, x1 + m), min(im.height, y1 + m)))
        if larg: im = im.resize((larg, round(im.height * larg / im.width)), Image.LANCZOS)
        im.save(nome, **({'quality': q, 'method': 6} if str(nome).endswith('webp') else {})); return im

def quadro(w, h, sem=3, cor=(29, 58, 50), manchas=1.0):
    """a lousa verde-escura, com o apagado de ontem ainda visível: arcos largos de apagador e pó no fundo"""
    r = np.random.default_rng(sem); fy, fx = np.fft.fftfreq(h)[:, None], np.fft.rfftfreq(w)[None]
    n = lambda k: (lambda x: (x / x.std()).astype(np.float32))(np.fft.irfft2(np.fft.rfft2(r.standard_normal((h, w))) * np.exp(-2 * (np.pi * k) ** 2 * (fx ** 2 + fy ** 2)), (h, w)))  # borrão que emenda nas bordas
    base = np.ones((h, w, 3), np.float32) * (np.array(cor, np.float32) / 255); base *= (1 + .035 * n(140) + .02 * n(1.0) + .018 * n(3))[..., None]
    arco = np.zeros((h, w), np.float32)
    for _ in range(int(w * h / 90000 * manchas) + 3):
        cx, cy, R, a0 = r.uniform(-.1, 1.1) * w, r.uniform(-.1, 1.1) * h, r.uniform(160, 420), r.uniform(0, 360); m = np.zeros((h, w), np.uint8)
        cv2.ellipse(m, (int(cx), int(cy)), (int(R), int(R * r.uniform(.45, .9))), r.uniform(-30, 30), a0, a0 + r.uniform(40, 95), 255, int(r.uniform(46, 90)), cv2.LINE_AA)
        f = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 9); arco = np.maximum(arco, f * r.uniform(.35, 1))
    po = arco * np.clip(.55 + .28 * n(2.2) + .3 * n(30), 0, 1.4) * .062 + np.clip(n(60), 0, 3) * .010
    base = base * (1 - po[..., None]) + np.array([.86, .9, .84], np.float32) * po[..., None]
    return Image.fromarray((base.clip(0, 1) * 255 + r.uniform(0, 1, (h, w, 1))).clip(0, 255).astype(np.uint8))
