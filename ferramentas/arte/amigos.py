"""Os amigos da fazenda: Seu Bento (bode anglo-nubiano velho), Nina (ovelha Suffolk) e o Ajudante (contorno tracejado, sem rosto)."""
from giz import *
from collie import PELO
E = lambda cx, cy, a, b, n=14, g=0: [(cx + a * math.cos(t) * math.cos(g) - b * math.sin(t) * math.sin(g), cy + a * math.cos(t) * math.sin(g) + b * math.sin(t) * math.cos(g)) for t in np.linspace(0, 2 * math.pi, n + 1)[:-1]]

def bento(e=2):
    """bode anglo-nubiano: perfil convexo, orelhas longas e caídas, chifres para trás, barba branca, pelagem castanha malhada"""
    s = Lousa(720, 800, e); CAST, ESC, CLA = '#a8703c', '#5b3a22', '#e3b57c'
    s.esfrega([(90, 762), (360, 748), (640, 762), (360, 778)], BRANCO, .26, 0, 6)
    # pernas do lado de lá
    for x, dx in ((268, 6), (548, 10)):
        p = [(x - 20, 520), (x + 26, 520), (x + 20, 620), (x + 14, 660), (x + 16, 735), (x - 14, 735), (x - 10, 660), (x - 18, 610)]; s.solido(p, '#3d2718', .98); s.lado(p, CAST, .28, 85)
    # rabo curto erguido
    rabo = [(596, 330), (626, 296), (650, 268), (664, 282), (650, 322), (618, 362)]; s.solido(rabo, ESC); s.pelo(rabo, lambda x, y: -50, 40, 24, 3, CLA, .7); s.linha(rabo, 3.6, BRANCO, .8)
    # tronco
    tr = [(214, 330), (270, 306), (360, 316), (460, 312), (560, 306), (612, 336), (624, 410), (604, 490), (548, 530), (440, 556), (330, 552), (240, 520), (196, 440)]
    s.apaga(tr); s.solido(tr, '#7a4d2a', .98); s.esfrega(tr, CAST, .6, 10, 4)
    s.pelo(tr, lambda x, y: 12 + (y - 330) * .22, 300, 30, 2.6, CLA, .5); s.pelo([(230, 480), (420, 520), (590, 470), (560, 530), (430, 556), (260, 530)], lambda x, y: 30, 110, 30, 3, '#452a17', .8)
    for m in ([(330, 340), (380, 330), (410, 370), (380, 410), (336, 396)], [(470, 380), (530, 366), (556, 410), (520, 450), (474, 430)], [(420, 470), (450, 460), (462, 490), (434, 506)]): s.esfrega(m, BRANCO, .6, 20, 2); s.pelo(m, lambda x, y: 18, 46, 20, 2.8, BRANCO, .8)
    s.linha([(270, 306), (360, 316), (460, 312), (560, 306), (612, 336), (624, 410), (604, 490)], 4.6, BRANCO, .85); s.linha([(300, 545), (340, 553), (440, 557), (520, 540)], 4.4, BRANCO, .8)
    # pernas do lado de cá, com joelho, jarrete e casco fendido
    for p, casco in (([(226, 480), (292, 500), (284, 590), (272, 636), (268, 700), (270, 734), (230, 734), (236, 700), (238, 640), (228, 590)], 250), ([(540, 440), (614, 420), (622, 500), (600, 566), (612, 620), (604, 690), (606, 734), (566, 734), (572, 690), (578, 630), (560, 580), (538, 520)], 586)):
        s.apaga(p); s.solido(p, '#7a4d2a', .98); s.esfrega(p, CAST, .55, 85, 2); s.pelo(p, lambda x, y: 88, 80, 24, 2.6, CLA, .5, dentro=s.mask(p)); s.linha(p[1:7] if casco == 250 else p[1:7], 4.2, BRANCO, .82); s.linha(p[7:] , 4.2, BRANCO, .82)
        k = [(casco - 21, 732), (casco + 21, 732), (casco + 27, 762), (casco - 27, 762)]; s.apaga(k, solto=True); s.solido(k, '#1b1712', 1, solto=True); s.linha(k, 3.6, BRANCO, .85, fecha=True, reto=True); s.linha([(casco, 738), (casco, 760)], 3, BRANCO, .8)
    # pescoço
    pc = [(214, 250), (290, 236), (330, 290), (330, 400), (290, 500), (230, 500), (196, 420), (188, 320)]
    s.apaga(pc); s.solido(pc, '#7a4d2a', .98); s.esfrega(pc, CAST, .6, 70, 3); s.pelo(pc, lambda x, y: 82, 130, 32, 2.8, CLA, .52); s.linha([(196, 320), (194, 400), (222, 480)], 4.4, BRANCO, .82); s.linha([(296, 236), (322, 272), (336, 306)], 4.2, BRANCO, .75)
    # chifres: curva para trás, com anéis
    for dx, dy, c in ((22, -4, '#8b8266'), (0, 0, '#c9bd95')):
        ch = [(222 + dx, 150 + dy), (236 + dx, 96 + dy), (280 + dx, 52 + dy), (340 + dx, 44 + dy), (388 + dx, 72 + dy), (402 + dx, 112 + dy), (384 + dx, 100 + dy), (340 + dx, 80 + dy), (296 + dx, 92 + dy), (270 + dx, 124 + dy), (262 + dx, 156 + dy)]
        s.apaga(ch); s.solido(ch, '#4a4433', .98); s.esfrega(ch, c, .8, 30, 2)
        for (a, b) in (((232, 118), (268, 130)), ((246, 90), (280, 108)), ((268, 66), (296, 92)), ((298, 50), (314, 84)), ((330, 45), (334, 80)), ((358, 52), (352, 84))): s.linha([(a[0] + dx, a[1] + dy), (b[0] + dx, b[1] + dy)], 2.8, '#3c3626', .85, po=0)
        s.linha(ch, 4.2, BRANCO, .85)
    # cabeça de perfil, virada para a esquerda, nariz convexo
    cab = [(262, 152), (222, 148), (182, 172), (146, 212), (112, 258), (88, 300), (84, 330), (100, 350), (134, 352), (172, 340), (214, 326), (262, 306), (292, 262), (292, 200)]
    s.apaga(cab); s.solido(cab, '#7a4d2a', .98); s.esfrega(cab, CAST, .62, 130, 3); s.pelo(cab, lambda x, y: 135, 150, 22, 2.6, CLA, .5, dentro=s.mask(cab))
    fc = [(84, 326), (90, 298), (112, 262), (134, 270), (146, 306), (134, 350), (100, 350)]; s.esfrega(fc, '#ead9c0', .8, 120, 2.5); s.pelo(fc, lambda x, y: 130, 40, 14, 2.6, BRANCO, .75, dentro=s.mask(fc))
    ld = [(190, 176), (212, 160), (196, 206), (160, 256), (140, 262), (160, 220)]; s.esfrega(ld, BRANCO, .55, 130, 2); s.pelo(ld, lambda x, y: 132, 34, 20, 2.8, BRANCO, .8)
    s.linha([(262, 152), (222, 148), (182, 172), (146, 212), (112, 258), (88, 300), (84, 330), (100, 350), (134, 352), (172, 341)], 4.8, BRANCO, .92)
    s.linha([(94, 306), (102, 300), (110, 306)], 4, '#1b1712', .98, po=0); s.linha([(94, 336), (120, 330), (146, 322), (160, 312)], 3.4, '#1b1712', .95, po=0)
    # olho: pupila deitada, como em todo bode; pálpebra pesada
    ol = [(186, 222), (204, 208), (226, 212), (234, 226), (214, 236), (194, 234)]; s.solido(ol, '#120d09'); s.solido(E(211, 222, 15, 11), '#d9a441'); s.solido([(200, 219), (222, 219), (222, 226), (200, 226)], '#0b0806', solto=True); s.solido(E(205, 217, 3, 3, 8), '#ffffff')
    s.linha([(180, 220), (202, 205), (228, 208), (242, 224)], 4.4, BRANCO, .92); s.linha([(188, 202), (208, 190), (232, 194)], 5, '#ead9c0', .85); s.linha([(196, 240), (216, 242), (232, 236)], 2.4, '#3a2413', .8, po=0)
    # orelha longa, caída
    ore = [(262, 190), (288, 186), (318, 220), (338, 280), (340, 340), (322, 376), (296, 372), (276, 326), (262, 266), (252, 214)]
    s.apaga(ore); s.solido(ore, ESC); s.esfrega(ore, '#8a5a31', .6, 80, 3); s.pelo(ore, lambda x, y: 78, 70, 30, 2.8, CLA, .5, dentro=s.mask(ore)); s.linha(ore, 4.6, BRANCO, .88, fecha=True); s.linha([(284, 214), (304, 270), (312, 336)], 3, '#2c1a0d', .7, po=0)
    # barba comprida
    bb = [(128, 346), (170, 340), (196, 334), (188, 384), (172, 430), (150, 470), (138, 430), (128, 390)]; s.apaga(bb); s.solido(bb, '#2a4744', .9); s.esfrega(bb, BRANCO, .7, 95, 2.5); s.pelo(bb, lambda x, y: 96, 120, 46, 3.2, BRANCO, .9); s.pelo(bb, lambda x, y: 98, 24, 40, 2.4, '#8aa3a1', .8)
    # topete
    s.pelo([(222, 150), (258, 146), (264, 172), (230, 182)], lambda x, y: 130, 46, 34, 3.2, CLA, .85)
    # caneta de giz atrás da orelha
    s.solido([(248, 176), (330, 152), (334, 164), (252, 189)], '#5fa0cc', .98, solto=True); s.lado([(248, 176), (330, 152), (334, 164), (252, 189)], AZUL, .75, -16, solto=True); s.linha([(248, 176), (330, 152), (334, 164), (252, 189)], 2.4, '#d9eefb', .85, fecha=True, reto=True)
    return s

def nina(e=2):
    """ovelha Suffolk: cara e pernas pretas e lisas, lã branca em cachos, orelhas para os lados"""
    s = Lousa(720, 640, e); r = np.random.default_rng(5)
    s.esfrega([(110, 604), (360, 592), (620, 604), (360, 618)], BRANCO, .26, 0, 6)
    def perna(x, fundo=False):
        p = [(x - 21, 430), (x + 23, 430), (x + 17, 500), (x + 13, 540), (x + 15, 582), (x - 15, 582), (x - 11, 540), (x - 16, 500)]; s.solido(p, PRETO if not fundo else '#16211f', .98); s.pelo(p, lambda x, y: 90, 46, 20, 2.3, PELO, .42 if not fundo else .3, dentro=s.mask(p))
        s.linha([(x - 20, 440), (x - 16, 500), (x - 11, 540), (x - 15, 580)], 3.8, BRANCO, .8 if not fundo else .5); s.linha([(x + 22, 440), (x + 17, 500), (x + 13, 540), (x + 15, 580)], 3.8, BRANCO, .8 if not fundo else .5)
        k = [(x - 17, 580), (x + 17, 580), (x + 23, 604), (x - 23, 604)]; s.solido(k, '#070d0d', solto=True); s.linha(k, 3.4, BRANCO, .85 if not fundo else .5, fecha=True, reto=True); s.linha([(x, 584), (x, 602)], 2.6, BRANCO, .7)
    perna(330, True); perna(548, True); perna(388); perna(600)
    # lã: massa cheia, com borda de cachos
    borda = [(262, 236), (300, 178), (360, 150), (430, 144), (500, 152), (566, 176), (616, 222), (642, 290), (636, 366), (600, 424), (540, 456), (470, 468), (400, 468), (330, 458), (274, 424), (246, 360), (244, 296)]
    s.apaga(borda); s.solido(borda, '#48615d', .98); s.esfrega(borda, '#eef0e4', .86, -20, 5)
    s.esfrega([(300, 400), (460, 440), (620, 380), (600, 430), (460, 470), (330, 460)], '#6d8782', .55, 5, 14)
    def cacho(x, y, k, cor=BRANCO, p=.86, w=3.6):
        g = r.uniform(0, 6.28); t = np.linspace(0, 4.4 * math.pi / 2 + r.uniform(0, 1.4), 16); R = k * (1 - t / t[-1] * .78); s.linha(np.stack([x + R * np.cos(g + t), y + R * .92 * np.sin(g + t)], 1), w, cor, p, po=.03, treme=.5)
    q = curva(borda, True); d = 0; ult = q[0]
    pol = q.astype(np.float32); pts = []
    for y in range(168, 462, 23):
        for x in range(258 + (y // 27 % 2) * 14, 640, 25):
            X, Y = x + r.uniform(-6, 6), y + r.uniform(-6, 6)
            if cv2.pointPolygonTest(pol, (float(X), float(Y)), True) > 10: pts.append((X, Y))
    for X, Y in pts: cacho(X, Y, r.uniform(12, 16.5), '#8ea7a1' if r.random() < (.62 if Y > 370 else .22) else BRANCO, .85)
    for p in q[::11]: 
        c = np.array([445, 306]); v = (p - c) / np.hypot(*(p - c)); cacho(*(p - v * 3), r.uniform(14, 18), BRANCO, .95, 4.2)
    for x0 in (330, 388, 548, 600):
        for i in range(5): cacho(x0 - 32 + i * 16, 452 + r.uniform(-5, 7), 13, BRANCO, .93, 4)
    # rabinho
    for i in range(6): cacho(650 + r.uniform(-6, 9), 270 + i * 15, 12, BRANCO, .92, 4)
    # cabeça preta e lisa, três quartos, orelhas para os lados
    s.gira(dx=64, dy=-6)
    # sino no pescoço, com fita coral
    s.linha([(148, 384), (170, 414), (204, 424), (240, 412), (266, 378)], 13, '#c9604d', 1.1, po=0); s.linha([(148, 384), (170, 414), (204, 424), (240, 412), (266, 378)], 9, CORAL, .7, po=0)
    si = [(186, 424), (222, 424), (232, 462), (240, 474), (168, 474), (176, 462)]; s.apaga(si); s.solido(si, '#8a6a1c'); s.lado(si, AMARELO, .68, 60); s.linha(si, 3.8, '#fff3c4', .9, fecha=True); s.solido(E(204, 480, 8, 7), '#fff3c4')
    for ore, g in (([(136, 224), (104, 204), (62, 204), (34, 224), (52, 246), (92, 256), (134, 252)], 188), ([(270, 218), (304, 192), (346, 184), (376, 198), (362, 222), (322, 240), (276, 246)], -10)):
        s.apaga(ore); s.solido(ore, PRETO, .98); s.pelo(ore, lambda x, y: g, 36, 24, 2.3, PELO, .5, dentro=s.mask(ore)); s.linha(ore, 4.4, BRANCO, .88, fecha=True); m = np.mean(ore, 0); s.linha([(m[0] - 24, m[1] + 6), (m[0], m[1] + 3), (m[0] + 24, m[1])], 5, CORAL, .5)
    cab = [(204, 150), (250, 164), (276, 206), (274, 260), (256, 316), (240, 366), (222, 396), (196, 402), (170, 390), (156, 356), (142, 306), (130, 252), (134, 200), (160, 162)]
    s.apaga(cab); s.solido(cab, PRETO, .98); s.pelo(cab, lambda x, y: 92 + (x - 204) * -.1, 170, 20, 2.2, PELO, .44, dentro=s.mask(cab)); s.pelo([(194, 210), (214, 210), (214, 340), (194, 340)], lambda x, y: 90, 30, 26, 3, '#c7d6d6', .5)
    s.linha(cab, 4.8, BRANCO, .9, fecha=True)
    for sx in (-1, 1):
        cx, cy = 204 + sx * 41, 246; X = lambda p: [(cx + sx * x, cy + y) for x, y in p]
        ol = X([(-20, 3), (-8, -13), (8, -14), (20, -3), (14, 11), (-6, 13)]); s.solido(ol, '#050909'); s.solido(E(cx, cy - 1, 14, 12), '#cf9a4a'); s.solido([(cx - 9, cy - 4), (cx + 9, cy - 4), (cx + 9, cy + 3), (cx - 9, cy + 3)], '#050909', solto=True); s.solido(E(cx - 5, cy - 6, 3.4, 3.4, 8), '#ffffff')
        s.linha(X([(-24, 5), (-10, -16), (9, -17), (25, -3)]), 4.2, BRANCO, .92)
        for a, b in (((16, -14), (27, -23)), ((22, -8), (34, -13))): s.linha(X([a, b]), 2.6, BRANCO, .85, po=0)
        s.linha([(204 + sx * 7, 366), (204 + sx * 16, 356), (204 + sx * 21, 362)], 4, '#c7d6d6', .85, po=0)
    s.linha([(204, 368), (204, 382)], 3.2, '#c7d6d6', .85, po=0); s.linha([(180, 380), (192, 389), (204, 383), (216, 389), (229, 379)], 3.4, '#c7d6d6', .88, po=0)
    # topete de lã
    for i in range(16): cacho(204 + r.uniform(-46, 46), 150 + r.uniform(-20, 16), r.uniform(12, 17), BRANCO, .95, 4)
    return s

def ajudante(forma='nuvem', e=2):
    """o agente: só um contorno tracejado que muda de forma conforme a tarefa. Sem rosto. Por dentro, o cursor de um terminal"""
    s = Lousa(520, 520, e); A = AZUL
    F = {'nuvem': [(110, 330), (84, 270), (112, 214), (168, 200), (196, 142), (262, 118), (330, 140), (360, 192), (420, 208), (446, 266), (424, 326), (366, 352), (300, 350), (240, 372), (170, 356)],
         'lupa': [(150, 210), (164, 150), (212, 112), (272, 108), (328, 138), (350, 196), (336, 252), (326, 268), (410, 352), (424, 384), (396, 410), (366, 396), (282, 314), (222, 320), (170, 280)],
         'martelo': [(120, 178), (128, 120), (170, 100), (300, 98), (352, 116), (404, 160), (396, 176), (330, 172), (296, 180), (292, 300), (298, 410), (272, 432), (238, 424), (234, 300), (230, 184), (160, 196)],
         'vassoura': [(330, 84), (356, 96), (318, 214), (300, 262), (346, 300), (350, 344), (322, 424), (250, 436), (170, 420), (110, 392), (150, 330), (196, 268), (246, 246), (270, 236), (292, 170)]}
    q = F[forma]
    for k, (dx, dy, p) in enumerate(((-13, 9, .35), (10, -8, .42))): s.linha([(x + dx, y + dy) for x, y in q], 4, A, p, fecha=True, traco=(16, 15), po=.04)
    s.esfrega(q, A, .16, 25, 10); s.linha(q, 7.5, '#d6ecfa', .9, fecha=True, traco=(27, 15))
    c = {'nuvem': (248, 256), 'lupa': (244, 214), 'martelo': (232, 142), 'vassoura': (232, 350)}[forma]
    s.linha([(c[0] - 44, c[1] - 26), (c[0] - 14, c[1]), (c[0] - 44, c[1] + 26)], 9, BRANCO, 1, reto=True); s.linha([(c[0] + 4, c[1] + 28), (c[0] + 48, c[1] + 28)], 9, AMARELO, 1.05, reto=True)
    # rastros de movimento: rabiscos soltos em volta
    for a in ((86, 402, 40), (430, 150, 28), (392, 440, 34)): t = np.linspace(0, 7, 18); s.linha(np.stack([a[0] + np.cos(t) * a[2] * t / 9, a[1] + np.sin(t) * a[2] * t / 9], 1), 3.2, A, .55, po=.02)
    return s
if __name__ == '__main__':
    import sys
    o = sys.argv[1]; q = sys.argv[2:]
    if not q or 'bento' in q: bento().salva(f'{o}/bento.png')
    if not q or 'nina' in q: nina().salva(f'{o}/nina.png')
    if not q or 'ajudante' in q:
        for f in ('nuvem', 'lupa', 'martelo', 'vassoura'): ajudante(f).salva(f'{o}/ajudante-{f}.png')
