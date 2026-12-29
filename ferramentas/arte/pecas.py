"""Peças de interface: contornos de giz (nove fatias), botões, moldura e calha de madeira, a lousa de fundo e o nome em giz."""
import sys
from giz import *
from PIL import ImageDraw, ImageFont
o = sys.argv[1]; FONTE = sys.argv[2]  # TTF da Cabin Sketch 700
def caixa(nome, cor, w=5, traco=None, p=.9, cheio=None, borda=9):
    s = Lousa(200, 120, 2, 4); q = [(borda + 8, borda), (100, borda - 1), (192 - borda, borda + 1), (200 - borda, borda + 8), (200 - borda + 1, 60), (200 - borda - 1, 112 - borda), (192 - borda, 120 - borda), (100, 121 - borda), (borda + 8, 120 - borda - 1), (borda, 112 - borda), (borda + 1, 60), (borda, borda + 8)]
    if cheio:
        m = s.mask(q); d = cv2.distanceTransform((m > .5).astype(np.uint8), cv2.DIST_L2, 5) / s.e
        s._poe(m * np.clip((d / 7 + .62 - s.G) / .25 + .5, 0, 1), cheio); s._poe(m * np.clip((d - 9) / 5, 0, 1), cheio)
    s.linha(q, w, cor, p, True, traco); s.salva(f'{o}/{nome}.webp', q=90)
caixa('cx-branco', '#e9ece0', 3.6); caixa('cx-traco', '#b9ccc4', 3.4, (11, 9)); caixa('cx-amarelo', AMARELO, 6); caixa('cx-verde', '#9be0a6', 6); caixa('cx-coral', '#ff9d86', 6); caixa('cx-azul', AZUL, 4.4)
caixa('btn-amarelo', '#fff0b8', 3, cheio='#f6d365'); caixa('btn-branco', BRANCO, 4.6)
# madeira: veios longos, com nós; serve à moldura, ao topo e à calha do giz
def madeira(w, h, sem=2, cor=((92, 60, 36), (142, 97, 58))):
    r = np.random.default_rng(sem); n = lambda a, b: (lambda x: x / x.std())(cv2.GaussianBlur(r.standard_normal((h * 3, w + 400)).astype(np.float32), (0, 0), sigmaX=a, sigmaY=b)[h:2 * h, 200:200 + w])
    v = np.sin(np.arange(h)[:, None] / 5.5 + 2.2 * n(160, 9) + .5 * n(60, 3)) * .5 + .28 * n(70, .7) + .2 * n(200, 14); f = np.clip(.5 + .3 * v, 0, 1)[..., None]
    im = np.array(cor[0]) * (1 - f) + np.array(cor[1]) * f; im = im * (1 - .16 * np.clip(n(40, .6) - 1.1, 0, 1))[..., None]
    return im.astype(np.float32)
def emenda(im, k):  # emenda horizontal: mistura o fim com o começo
    a = np.linspace(0, 1, k)[None, :, None]; w = im.shape[1] - k; r = im[:, :w].copy(); r[:, :k] = im[:, :k] * a + im[:, w:] * (1 - a); return r
t = emenda(madeira(1400, 128), 200); g = np.linspace(1.12, .8, 128)[:, None, None]; Image.fromarray((t * g).clip(0, 255).astype(np.uint8)).save(f'{o}/madeira.webp', quality=82, method=6)
S, B = 360, 46; m = np.zeros((S, S, 4), np.float32); hz = madeira(S, B, 5); vt = np.transpose(madeira(S, B, 8), (1, 0, 2)); yy, xx = np.mgrid[0:S, 0:S]
perfil = lambda d: .72 + .5 * np.sin(np.clip(d / B, 0, 1) * math.pi) ** .6 * np.where(d < B * .5, 1.02, .9)
for q, dist in ((np.pad(hz, ((0, S - B), (0, 0), (0, 0))), yy), (np.pad(hz[::-1], ((S - B, 0), (0, 0), (0, 0))), S - 1 - yy), (np.pad(vt, ((0, 0), (0, S - B), (0, 0))), xx), (np.pad(vt[:, ::-1], ((0, 0), (S - B, 0), (0, 0))), S - 1 - xx)):
    d = np.minimum.reduce([yy, xx, S - 1 - yy, S - 1 - xx]); k = (dist == d) & (dist < B); luz = perfil(dist) * (1.08 if dist is yy or dist is xx else .86); m[k, :3] = (q * luz[..., None])[k]; m[k, 3] = 255
d = np.minimum.reduce([yy, xx, S - 1 - yy, S - 1 - xx]); 
for x in (B // 2, S - B // 2):
    for y in (B // 2, S - B // 2): c = np.hypot(xx - x, yy - y); m[c < 5, :3] = [205, 188, 150]; m[(c < 5) & (yy > y + 1), :3] = [120, 104, 74]
so = (d >= B) & (d < B + 16); m[so, 3] = (np.clip(1 - (d - B) / 16, 0, 1) ** 2 * 120)[so]
cant = Image.new('L', (S * 4, S * 4), 0); ImageDraw.Draw(cant).rounded_rectangle((2, 2, S * 4 - 3, S * 4 - 3), 40, fill=255); m[..., 3] *= np.asarray(cant.resize((S, S), Image.LANCZOS), np.float32) / 255
Image.fromarray(m.clip(0, 255).astype(np.uint8), 'RGBA').save(f'{o}/moldura.webp', quality=88, method=6)
quadro(1600, 1200, 11).save(f'{o}/lousa.webp', quality=70, method=6)
# o nome em giz: letra cheia de giz deitado, contorno e a sombra apagada de uma tentativa anterior
s = Lousa(960, 250, 2, 3); f = ImageFont.truetype(FONTE, 370)
def letra(dx=0, dy=0): i = Image.new('L', (s.W, s.H), 0); ImageDraw.Draw(i).text((60 + dx, 20 + dy), 'Collie.dev', font=f, fill=255); return np.asarray(i, np.float32) / 255
s.lado(None, BRANCO, .22, -20, .34, mask=letra(20, 14)); M = letra(); s.solido(None, '#1b3830', .9, mask=M); s.lado(None, BRANCO, .74, -52, mask=M)
s._poe(s._giz(cv2.GaussianBlur(cv2.morphologyEx(M, cv2.MORPH_GRADIENT, np.ones((7, 7))), (0, 0), 1), .95), BRANCO)
s.linha([(70, 226), (300, 218), (560, 222), (760, 214), (886, 220)], 8, AMARELO, .85); s.salva(f'{o}/logo.webp', corta=True, larg=1100, q=84)
# calha: apagador e tocos de giz
s = Lousa(420, 90, 2, 5)
s.solido([(20, 24), (150, 24), (150, 52), (20, 52)], '#8e613a', solto=True); s.lado([(20, 24), (150, 24), (150, 52), (20, 52)], '#c79a67', .5, 0, solto=True); s.solido([(16, 52), (154, 52), (154, 78), (16, 78)], '#3c4a55', solto=True); s.lado([(16, 60), (154, 60), (154, 78), (16, 78)], BRANCO, .45, 0, solto=True)
for x, c, w in ((180, BRANCO, 66), (258, AMARELO, 52), (322, CORAL, 40), (374, AZUL, 30)): q = [(x, 62), (x + w, 60), (x + w, 76), (x, 78)]; s.solido(q, tuple(rgb(c) * .86), solto=True); s.lado(q, c, .75, 0, solto=True); s.solido([(x, 72), (x + w, 70), (x + w, 76), (x, 78)], tuple(rgb(c) * .62), .8, solto=True)
s.salva(f'{o}/calha.webp', corta=True, larg=640, q=86)
