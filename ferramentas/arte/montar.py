"""Monta img/ a partir das peças renderizadas. Uso: python3 montar.py PASTA_DOS_BICHOS_E_CENAS PASTA_DAS_PECAS ../../img"""
import sys, os, shutil, glob
from giz import *
from amigos import E as elipse
from PIL import ImageDraw
F, P, D = sys.argv[1:4]; os.makedirs(f'{D}/selos', exist_ok=True)
A = lambda f: Image.open(f).convert('RGBA'); larg = lambda im, w: im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
sv = lambda im, n, q=84: im.save(f'{D}/{n}', quality=q, method=6)
for h in ('normal', 'pisca', 'feliz', 'preocupa'): sv(larg(A(f'{F}/collie-{h}.png'), 480), f'collie{"" if h == "normal" else "-" + h}.webp')
def corta(im, m=12): x0, y0, x1, y1 = im.getchannel('A').point(lambda v: 255 if v > 30 else 0).getbbox(); return im.crop((max(0, x0 - m), max(0, y0 - m), min(im.width, x1 + m), min(im.height, y1 + m)))
sv(larg(corta(A(f'{F}/bento.png')), 460), 'bento.webp'); sv(larg(corta(A(f'{F}/nina.png')), 460), 'nina.webp')
for f in ('nuvem', 'lupa', 'martelo', 'vassoura'): sv(larg(A(f'{F}/ajudante-{f}.png'), 320), f'ajudante{"" if f == "nuvem" else "-" + f}.webp', 82)
fundo = quadro(400, 400, 21)
def redondo(im, cx, cy, l, aro=BRANCO, w=9):
    """recorte dentro de um círculo de giz, sobre a lousa"""
    L = int(im.width * l); x, y = int(im.width * cx - L / 2), int(im.height * cy - L / 2); b = fundo.convert('RGBA'); b.alpha_composite(im.crop((x, y, x + L, y + L)).resize((400, 400), Image.LANCZOS))
    m = Image.new('L', (800, 800), 0); ImageDraw.Draw(m).ellipse((34, 34, 766, 766), fill=255); r = Image.new('RGBA', (400, 400)); r.paste(b, (0, 0), m.resize((400, 400), Image.LANCZOS))
    s = Lousa(200, 200, 2, 8); s.linha(elipse(100, 100, 91, 91, 24), w / 2, aro, 1, True); r.alpha_composite(s.rgba()); return r
CAB = {'collie': ('collie-normal', .475, .29, .80), 'collie-feliz': ('collie-feliz', .475, .29, .80), 'collie-preocupa': ('collie-preocupa', .475, .29, .80), 'bento': ('bento', .33, .33, .58), 'nina': ('nina', .37, .40, .52), 'ajudante': ('ajudante-nuvem', .51, .48, .92)}
for n, (f, cx, cy, l) in CAB.items(): sv(redondo(A(f'{F}/{f}.png'), cx, cy, l, AZUL if n == 'ajudante' else BRANCO).resize((200, 200), Image.LANCZOS), f'retrato-{n}.webp', 88)
for n in range(1, 13):
    for m in ('tracejado', 'traco', 'pronto'): sv(larg(A(f'{F}/cena-{n:02d}-{m}.png'), 620), f'cena-{n:02d}-{m}.webp', 78 if m == 'pronto' else 70)
for f in glob.glob(f'{P}/*.webp'): shutil.copy(f, D)
C = lambda n: A(f'{F}/cena-{n:02d}-pronto.png')
SEL = {'primeira': (C(1), .45, .5, .74, AMARELO), 'ato-1': (C(2), .5, .55, .74, AMARELO), 'ato-2': (C(5), .5, .55, .74, CORAL), 'ato-3': (C(8), .5, .62, .6, AZUL), 'ato-4': (C(12), .5, .56, .74, VERDE), 'projeto': (A(f'{F}/collie-feliz.png'), .475, .3, .8, AMARELO),
       'revisao': (C(6), .3, .5, .55, AZUL), 'sequencia': (C(7), .52, .55, .7, CORAL), 'calibrado': (C(10), .5, .5, .8, AMARELO), 'transferir': (C(3), .5, .45, .6, VERDE), 'combinados': (C(2), .5, .56, .34, BRANCO), 'provas': (C(5), .66, .48, .34, CORAL), 'cacador': (C(4), .45, .55, .42, BRANCO)}
for n, a in SEL.items(): sv(redondo(*a, w=13).resize((200, 200), Image.LANCZOS), f'selos/{n}.webp', 86)
g = redondo(A(f'{F}/collie-normal.png'), .475, .275, .78, AMARELO, 12)
for t, n in ((32, 'favicon-32.png'), (192, 'icone-192.png'), (512, 'icone-512.png')): g.resize((t, t), Image.LANCZOS).save(f'{D}/{n}', optimize=True)
at = fundo.resize((180, 180)).convert('RGBA'); at.alpha_composite(g.resize((164, 164), Image.LANCZOS), (8, 8)); at.convert('RGB').save(f'{D}/apple-touch-icon.png', optimize=True)
q = quadro(1200, 630, 17); cola = lambda im, x, y: q.paste(im, (x, y), im)
for i, k in enumerate((2, 5, 7, 9, 10, 12)): cola(larg(C(k), 250), 40 + (i % 3) * 245, 258 + (i // 3) * 180)
cola(larg(A(f'{P}/logo.webp'), 640), 70, 50); cola(larg(A(f'{F}/collie-normal.png'), 430), 772, 18); q.save(f'{D}/og.jpg', quality=88, optimize=True)
