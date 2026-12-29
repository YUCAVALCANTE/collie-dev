"""Os 12 trechos de pasto, um por mundo, em três pontos: tracejado (ainda não visto), traço branco (aberto) e colorido (concluído)."""
import sys
from giz import *
from amigos import E
OP = [None]
class Cena(Lousa):
    def __init__(s, modo, sem=1): super().__init__(640, 460, 2, sem); s.m = modo
    def f(s, pts, cor=None, op=.72, w=4.2, ang=20, linha=BRANCO, fecha=True, reto=False, lado=None, solto=None):
        """forma: apaga o que está atrás, enche de cor e contorna"""
        solto = reto if solto is None else solto; q = pts; s.apaga(q, .97, solto=solto)
        if s.m == 'pronto':
            if cor: s.solido(q, tuple(rgb(cor) * .45), .85, solto=solto); s.esfrega(q, cor, op, ang, 1.6, solto=solto); s.lado(q, lado or cor, .42, ang - 50, .8, solto=solto)
        s.t(pts, w, linha, fecha, reto)
    def t(s, pts, w=4.2, cor=BRANCO, fecha=False, reto=False, p=.86):
        if s.m == 'tracejado': s.linha(pts, max(2.6, w * .8), '#c3d2cb', .66, fecha, (13, 12), reto=reto, po=.03)
        else: s.linha(pts, w, cor if s.m == 'pronto' else BRANCO, p, fecha, reto=reto)
    def d(s, fn):  # detalhe que só aparece colorido
        if s.m == 'pronto': fn()
    def chao(s, y=330, cor=VERDE, alt=70):
        """um morro que se desfaz nas bordas"""
        q = [(66, y + 40), (150, y + 10), (300, y - 2), (460, y + 8), (574, y + 38), (548, y + alt), (320, y + alt + 20), (92, y + alt)]
        if s.m == 'pronto':
            s.esfrega(q, cor, .5, 4, 16); s.pelo(q, lambda x, yy: -90 + (x - 320) * .05, 120, 15, 2.6, '#cfeacb', .6)
        s.t([(52, y + 36), (150, y + 8), (300, y - 6), (460, y + 5), (588, y + 36)], 4)
    def sol(s, x, y, r, cor=AMARELO):
        s.f(E(x, y, r, r), cor, .85); 
        for a in np.linspace(0, 6.28, 11)[:-1]: s.t([(x + (r + 10) * math.cos(a), y + (r + 10) * math.sin(a)), (x + (r + 24) * math.cos(a), y + (r + 24) * math.sin(a))], 4, cor)
    def arvore(s, x, y, k=1, cor='#7fbf8a'):
        s.f([(x - 8 * k, y), (x - 6 * k, y - 50 * k), (x + 6 * k, y - 50 * k), (x + 9 * k, y)], '#a8703c', w=3.4)
        s.f([(x - 40 * k, y - 60 * k), (x - 44 * k, y - 92 * k), (x - 20 * k, y - 124 * k), (x + 14 * k, y - 126 * k), (x + 42 * k, y - 98 * k), (x + 40 * k, y - 64 * k), (x + 4 * k, y - 46 * k)], cor)
    def ovelha(s, x, y, k=1, lado=1):
        X = lambda p: [(x + lado * a * k, y + b * k) for a, b in p]
        for a in (-20, -8, 14, 24): s.t(X([(a, 16), (a, 38)]), 4.2 * max(.8, k), BRANCO, reto=True)
        s.f(X([(-34, 0), (-30, -18), (-14, -26), (0, -24), (14, -28), (30, -18), (36, 0), (28, 16), (10, 20), (-8, 18), (-26, 16)]), '#f4f1e6', .9, 3.4)
        s.f(X([(-30, -20), (-46, -26), (-58, -14), (-56, 2), (-44, 8), (-32, -4)]), '#26302f', .9, 3.2)
    def cerca(s, x0, x1, y, n=5, h=64):
        for yy in (y - h * .72, y - h * .34): s.f([(x0 - 8, yy - 5), (x1 + 8, yy - 3), (x1 + 8, yy + 6), (x0 - 8, yy + 5)], OCRE, w=3, reto=True)
        for x in np.linspace(x0, x1, n): s.f([(x - 7, y), (x - 7, y - h), (x, y - h - 9), (x + 7, y - h), (x + 7, y)], OCRE, w=3.2, reto=True)

def c1(s):  # Whistle: o apito, com o som saindo, sobre o pasto
    s.chao(350)
    corpo = [(210, 190), (330, 184), (432, 182), (436, 214), (336, 222), (332, 262), (300, 306), (246, 320), (194, 300), (166, 256), (176, 212)]
    s.f(corpo, CORAL, .85); s.f(E(248, 254, 40, 40), '#c9604d', .9); s.f(E(256, 262, 16, 16), AMARELO, .95, 3)
    s.f([(300, 184), (336, 184), (336, 204), (306, 204)], '#26302f', .9, 3.4, reto=True); s.f([(410, 180), (440, 180), (442, 216), (412, 216)], '#f4f1e6', .7, 3.4, reto=True)
    s.t([(186, 214), (150, 190), (110, 200), (92, 240), (110, 290), (90, 330)], 4.6, AZUL)
    for k, r in enumerate((34, 60, 88)): s.t([(326 + r * math.cos(a), 168 + r * math.sin(a)) for a in np.linspace(-2.3, -.9, 9)], 5 - k * .6, AMARELO)
def c2(s):  # Brief: a porteira com o bilhete pregado
    s.sol(520, 104, 32); s.chao(352)
    for x in (110, 520): s.f([(x - 14, 396), (x - 14, 190), (x, 172), (x + 14, 190), (x + 14, 396)], OCRE, .85, reto=True)
    for y in (226, 280, 334): s.f([(124, y), (506, y - 4), (506, y + 16), (124, y + 20)], OCRE, .75, 3.8, reto=True)
    s.f([(130, 344), (146, 354), (500, 236), (488, 224)], OCRE, .75, 3.8, reto=True)
    s.f([(246, 196), (388, 188), (394, 322), (252, 330)], '#f4f1e6', .95, reto=True); s.f(E(318, 202, 8, 8), CORAL, 1, 3)
    for i, (a, b) in enumerate(((268, 370), (268, 350), (270, 366), (270, 330))): s.d(lambda: s.linha([(a, 228 + i * 22), (b, 226 + i * 22)], 5, '#2b4a63', .95, reto=True, po=0))
    if s.m != 'pronto': [s.t([(270, 232 + i * 24), (360, 229 + i * 24)], 3.4) for i in range(3)]
def c3(s):  # Field: o campo em talhões, com a luneta de quem escolhe o que olhar
    s.sol(110, 92, 26)
    for q, c in (([(40, 250), (170, 210), (250, 226), (210, 330), (60, 366)], VERDE), ([(256, 226), (390, 206), (404, 320), (222, 336)], AMARELO), ([(396, 206), (520, 214), (604, 256), (580, 350), (412, 322)], '#6fae8f'), ([(66, 372), (214, 340), (404, 328), (400, 420), (180, 426)], '#d5a25f'), ([(412, 330), (578, 358), (540, 412), (410, 420)], VERDE)): s.f(q, c, .72, 3.8, solto=True, reto=True)
    def sulco(): 
        for k in range(5): s.linha([(270 + k * 26, 236), (250 + k * 34, 326)], 3, '#a87e24', .75, po=0)
        for k in range(6): s.linha([(100 + k * 50, 376), (130 + k * 46, 416)], 3, '#7a4d2a', .7, po=0)
        for k in range(7): s.linha([(440 + k * 20, 236 + (k % 2) * 40), (440 + k * 20, 226 + (k % 2) * 40)], 7, '#d8f0c9', .8, po=0)
    s.d(sulco); s.arvore(560, 262, .72); s.arvore(92, 304, .7); s.ovelha(520, 296, .62)
    s.f(E(326, 196, 86, 86), None); 
    if s.m == 'pronto': s.solido(E(326, 196, 86, 86), '#f0d06a', .55); s.lado(E(326, 196, 86, 86), AMARELO, .5, 60); [s.linha([(270 + k * 22, 130 + abs(k - 2.5) * 10), (262 + k * 25, 262 - abs(k - 2.5) * 10)], 5, '#a87e24', .8, po=0) for k in range(6)]
    s.t(E(326, 196, 88, 88), 9, '#dce8ee', True); s.t(E(326, 196, 76, 76), 3, BRANCO, True); s.f([(386, 262), (402, 248), (470, 324), (452, 342)], '#7a4d2a', .9, 4.4, reto=True)
def c4(s):  # Tracks: pegadas; uma delas não é de ninguém da fazenda
    s.chao(200, '#c99a5b', 170); s.t([(70, 236), (200, 206), (330, 200), (460, 208), (590, 240)], 3)
    def pata(x, y, g, cor, k=1):
        c, n = math.cos(math.radians(g)), math.sin(math.radians(g)); R = lambda p: [(x + (a * c - b * n) * k, y + (a * n + b * c) * k) for a, b in p]
        s.f(R(E(0, 10, 17, 14, 9)), cor, .95, 3); [s.f(R(E(a, b, 6.4, 9, 8)), cor, .95, 2.8) for a, b in ((-20, -8), (-8, -20), (8, -20), (20, -8))]
    for x, y in ((120, 392), (190, 338), (252, 374), (322, 306), (378, 340), (440, 270), (492, 300)): pata(x, y, 52, '#f4f1e6')
    for x, y in ((330, 414), (300, 350 - 90), (250, 250)): 
        s.f([(x - 17, y + 18), (x - 14, y - 8), (x - 4, y - 22), (x - 2, y + 18)], CORAL, .95, 3); s.f([(x + 17, y + 18), (x + 14, y - 8), (x + 4, y - 22), (x + 2, y + 18)], CORAL, .95, 3)
    s.t(E(276, 252, 74, 50), 5, CORAL, True); s.arvore(560, 214, .9); s.arvore(84, 226, .8)
def c5(s):  # Proof: o varal de provas
    s.chao(366)
    for x in (70, 570): s.f([(x - 9, 404), (x - 7, 112), (x + 7, 112), (x + 9, 404)], OCRE, .85, reto=True)
    s.t([(70, 128), (200, 158), (330, 166), (450, 156), (570, 126)], 4)
    for i, (x, y, c, ok) in enumerate(((118, 146, '#f4f1e6', 1), (238, 162, '#f4f1e6', 1), (358, 164, CORAL, 0), (470, 150, '#f4f1e6', 1))):
        g = (-3, 2, 6, -2)[i]; q = [(x, y), (x + 84, y + g), (x + 84 - g, y + 122), (x - g, y + 120)]; s.f(q, c, .95, reto=True)
        cx, cy = x + 42, y + 64; cor = '#2f7d5a' if ok else '#7d1f14'
        if ok: s.t([(cx - 20, cy), (cx - 5, cy + 16), (cx + 22, cy - 18)], 9, cor, reto=True)
        else: s.t([(cx - 18, cy - 18), (cx + 18, cy + 18)], 9, cor, reto=True); s.t([(cx + 18, cy - 18), (cx - 18, cy + 18)], 9, cor, reto=True)
        for dx in (14, 68): s.f([(x + dx - 4, y - 14), (x + dx + 4, y - 14), (x + dx + 4, y + 14), (x + dx - 4, y + 14)], AMARELO, .9, 2.4, reto=True)
def c6(s):  # Nose: o lampião e o rastro de cheiro que leva à toca
    s.chao(348)
    s.f([(430, 392), (436, 340), (474, 312), (522, 314), (556, 344), (560, 394)], '#7a4d2a', .85); s.f([(458, 392), (464, 354), (494, 338), (524, 354), (530, 392)], '#0b1413', 1)
    s.t([(236, 330), (290, 300), (330, 330), (300, 362), (270, 338), (330, 282), (400, 300), (440, 340), (488, 366)], 5.5, AMARELO)
    if s.m == 'pronto': s.esfrega(E(166, 236, 130, 130), AMARELO, .34, 0, 34)
    s.t([(120, 168), (124, 104), (166, 82), (208, 104), (212, 168)], 5); s.f([(118, 168), (214, 168), (204, 146), (128, 146)], '#8fa3a3', .9, reto=True)
    s.f([(126, 170), (206, 170), (218, 236), (206, 300), (126, 300), (114, 236)], '#f3dc92', .5); s.f([(166, 202), (188, 244), (180, 280), (166, 288), (152, 280), (146, 246)], '#f0a54a', 1, 3.4); s.f([(112, 300), (220, 300), (226, 334), (106, 334)], '#8fa3a3', .9, reto=True)
def c7(s):  # Old Barn: o celeiro velho
    s.sol(96, 96, 26); s.chao(352)
    s.f([(196, 380), (196, 222), (262, 150), (330, 112), (398, 150), (464, 222), (464, 380)], '#c9604d', .85, reto=True); s.f([(176, 232), (252, 140), (330, 94), (408, 140), (484, 232), (464, 238), (396, 160), (330, 120), (264, 160), (196, 238)], '#8fa3a3', .85, reto=True)
    def tabuas(): [s.linha([(x, 236 - max(0, 60 - abs(x - 330)) * .9), (x, 376)], 2.6, '#7d2d20', .85, reto=True, po=0) for x in range(218, 460, 22)]
    s.d(tabuas); s.f([(268, 380), (268, 268), (392, 268), (392, 380)], '#7d2d20', .9, 5, reto=True)
    for a, b in (((268, 268), (330, 380)), ((330, 268), (268, 380)), ((330, 268), (392, 380)), ((392, 268), (330, 380))): s.t([a, b], 5, reto=True)
    s.t([(330, 268), (330, 380)], 5, reto=True); s.f([(302, 176), (358, 176), (358, 226), (302, 226)], '#26302f', .95, reto=True); s.t([(302, 176), (358, 226)], 3.6, reto=True)
    s.f([(518, 384), (512, 350), (534, 326), (566, 328), (586, 352), (580, 386)], AMARELO, .85); s.d(lambda: s.pelo([(518, 384), (512, 350), (534, 326), (566, 328), (586, 352), (580, 386)], lambda x, y: 20, 50, 20, 2.6, '#a87e24', .8))
def c8(s):  # Fence: a cerca com portão e cadeado
    s.arvore(546, 340, 1.0); s.chao(356); s.cerca(74, 232, 402, 4, 124); s.cerca(420, 568, 402, 4, 124)
    s.f([(252, 402), (252, 236), (402, 236), (402, 402)], OCRE, .8, 4.6, reto=True); s.f([(270, 384), (270, 254), (384, 254), (384, 384)], '#26302f', .5, 3.4, reto=True)
    for y in (284, 322, 360): s.f([(270, y), (384, y), (384, y + 12), (270, y + 12)], OCRE, .75, 3, reto=True)
    s.t([(302, 292), (302, 258), (312, 236), (328, 230), (344, 236), (354, 258), (354, 292)], 9, '#dce8ee'); s.f([(288, 290), (368, 290), (371, 358), (285, 358)], AMARELO, .95, 5, reto=True); s.f(E(328, 316, 9, 9, 10), '#26302f', 1, 3); s.f([(324, 322), (332, 322), (335, 344), (321, 344)], '#26302f', 1, 3, reto=True)
def c9(s):  # Wolf: o lobo atrás das árvores, de noite
    if s.m == 'pronto': s.esfrega([(130, 130), (320, 84), (510, 120), (520, 300), (320, 350), (120, 310)], '#2f5273', .75, 8, 36)
    s.f([(150, 54), (190, 62), (206, 96), (188, 130), (148, 136), (172, 108), (174, 78)], '#f3e6a8', .95)
    lobo = [(236, 172), (248, 110), (282, 150), (320, 160), (358, 150), (392, 110), (404, 172), (424, 226), (402, 262), (380, 276), (356, 322), (320, 344), (284, 322), (260, 276), (238, 262), (216, 226)]
    s.f(lobo, '#5d6b73', .9); s.d(lambda: (s.pelo(lobo, lambda x, y: math.degrees(math.atan2(y - 230, x - 320)), 170, 22, 2.8, '#b9c6cc', .6), s.solido([(262, 262), (300, 246), (320, 262), (340, 246), (378, 262), (352, 316), (320, 336), (288, 316)], '#b9c6cc', .6, 4)))
    for sx in (-1, 1): s.f([(320 + sx * 24, 222), (320 + sx * 40, 204), (320 + sx * 66, 200), (320 + sx * 52, 224)], AMARELO, 1, 3.6); s.d(lambda: s.solido(E(320 + sx * 46, 212, 5, 8, 8), '#0b1413'))
    s.f([(302, 288), (338, 288), (332, 306), (320, 312), (308, 306)], '#0b1413', 1, 3.4); s.t([(320, 312), (320, 324)], 3.4); s.t([(296, 326), (320, 326), (344, 326)], 3.4)
    for x, k in ((112, 1.0), (206, .84), (440, .84), (532, 1.05)): s.f([(x, 392 - 250 * k), (x + 34 * k, 392 - 150 * k), (x + 22 * k, 392 - 152 * k), (x + 54 * k, 392 - 70 * k), (x + 34 * k, 392 - 72 * k), (x + 66 * k, 392), (x - 66 * k, 392), (x - 34 * k, 392 - 72 * k), (x - 54 * k, 392 - 70 * k), (x - 22 * k, 392 - 152 * k), (x - 34 * k, 392 - 150 * k)], '#2f6b58', .85, reto=True)
def c10(s):  # Scale: a balança pesa o tempo contra o trabalho
    s.chao(366); s.f([(306, 392), (312, 140), (328, 140), (334, 392)], OCRE, .9, reto=True); s.f([(242, 408), (256, 384), (384, 384), (398, 408)], OCRE, .9, reto=True)
    s.f([(136, 176), (320, 128), (504, 112), (506, 126), (322, 146), (140, 192)], AMARELO, .85, reto=True); s.f(E(320, 134, 16, 16, 10), CORAL, .95)
    for x, y, xx in ((140, 184, 140), (504, 120, 504)): s.t([(x, y), (xx - 62, y + 134)], 3.4, reto=True); s.t([(x, y), (xx + 62, y + 134)], 3.4, reto=True); s.f([(xx - 76, y + 134), (xx + 76, y + 134), (xx + 46, y + 164), (xx - 46, y + 164)], AMARELO, .85)
    s.f([(96, 318), (102, 238), (116, 222), (166, 222), (180, 238), (184, 318)], '#d5a25f', .95); s.t([(112, 238), (140, 246), (170, 238)], 4, CORAL); s.d(lambda: s.linha([(140, 262), (140, 304)], 5, '#7a4d2a', .9, po=0)); s.d(lambda: [s.linha([(140, 276 + i * 9), (140 + sx * 15, 266 + i * 9)], 4, '#7a4d2a', .9, po=0) for i in range(4) for sx in (-1, 1)])
    s.f([(496, 160), (512, 160), (512, 178), (496, 178)], '#dce8ee', .9, 3.4, reto=True); s.f(E(504, 214, 40, 40), '#f4f1e6', .95, 5); s.t([(504, 216), (504, 190)], 5, '#7d1f14', reto=True); s.t([(504, 216), (522, 224)], 5, '#7d1f14', reto=True)
def c11(s):  # Herd: dois grupos que vão para o mesmo portão
    s.sol(320, 84, 24); s.chao(230, VERDE, 190)
    s.cerca(268, 372, 262, 2, 60)
    if s.m == 'pronto': s.esfrega([(296, 262), (344, 262), (400, 420), (240, 420)], '#d5a25f', .55, 85, 8)
    for x, y, k in ((206, 270, .72), (120, 300, .85), (212, 336, 1), (96, 386, 1.1)): s.ovelha(x, y, k, -1)
    for x, y, k in ((440, 270, .72), (532, 300, .85), (436, 340, 1), (540, 388, 1.1)): s.ovelha(x, y, k, 1)
def c12(s):  # Homecoming: a casa acesa e o caminho de volta
    if s.m == 'pronto': s.esfrega([(120, 170), (320, 110), (520, 170), (520, 250), (320, 270), (120, 250)], '#d98a5a', .55, 4, 36)
    s.chao(300, VERDE, 120)
    s.f([(290, 316), (352, 316), (330, 350), (396, 384), (380, 428), (214, 428), (240, 386), (300, 352)], '#e6c58a', .85)
    s.f([(388, 118), (412, 118), (412, 172), (388, 172)], '#8fa3a3', .9, reto=True); s.t([(400, 108), (392, 88), (412, 72), (404, 50)], 5, '#dce8ee')
    s.f([(226, 318), (226, 204), (424, 204), (424, 318)], '#f1e4c8', .9, reto=True); s.f([(200, 212), (262, 134), (396, 134), (450, 212)], '#c9604d', .9, reto=True); s.d(lambda: [s.linha([(224 + i * 5, 196 - i * 18), (430 - i * 8, 196 - i * 18)], 2.8, '#7d2d20', .85, reto=True, po=0) for i in range(4)])
    s.f([(300, 318), (300, 248), (346, 248), (346, 318)], '#7a4d2a', .95, reto=True)
    for x in (246, 366): s.f([(x, 238), (x + 38, 238), (x + 38, 276), (x, 276)], AMARELO, 1, reto=True); s.t([(x + 19, 238), (x + 19, 276)], 3, '#7a4d2a', reto=True); s.t([(x, 257), (x + 38, 257)], 3, '#7a4d2a', reto=True)
    s.arvore(122, 326, 1.05); s.arvore(536, 324, .9); s.ovelha(440, 372, .72, 1); s.ovelha(168, 392, .8, -1)
CENAS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12]
def cena(n, modo): s = Cena(modo, n); CENAS[n - 1](s); return s
if __name__ == '__main__':
    o = sys.argv[1]; ms = sys.argv[2].split(',') if len(sys.argv) > 2 else ['tracejado', 'traco', 'pronto']; ns = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else range(1, 13)
    from multiprocessing import Pool
    def um(a): n, m = a; cena(n, m).salva(f'{o}/cena-{n:02d}-{m}.png')
    with Pool(4) as p: p.map(um, [(n, m) for n in ns for m in ms])
