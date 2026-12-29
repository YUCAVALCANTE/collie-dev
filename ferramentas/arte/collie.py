"""A Collie: border collie sentada, preta e branca, uma orelha em pé e a outra dobrada, pó de giz nas patas."""
from giz import *
AMB = '#c98a3a'
PELO = '#7f9aa0'
def corpo(s, cor_brilho=PELO):
    # cauda: sai de trás da anca direita, dá a volta e termina na ponta branca, com franja
    cauda = [(405, 742), (470, 790), (545, 782), (588, 720), (596, 640), (570, 588), (548, 600), (552, 660), (520, 705), (460, 690), (420, 680)]
    s.apaga(cauda); s.solido(cauda, PRETO, .97)
    s.pelo(cauda, lambda x, y: -75 if x > 520 else -15, 150, 34, 2.2, cor_brilho, .5)
    ponta = [(560, 650), (598, 660), (604, 610), (590, 560), (560, 528), (545, 560), (540, 600), (550, 630)]
    s.apaga(ponta); s.esfrega(ponta, BRANCO, .75, 80, 2); s.pelo(ponta, lambda x, y: -95, 130, 36, 3, BRANCO, .85)
    s.linha([(405, 744), (470, 791), (545, 783), (588, 721), (597, 655)], 4, BRANCO, .7)
    # ancas
    for sx in (1, -1):
        X = lambda p: [(300 + sx * (x - 300), y) for x, y in p]
        anca = X([(395, 560), (450, 590), (484, 660), (486, 735), (455, 790), (400, 806), (350, 790), (345, 700), (360, 610)])
        s.apaga(anca); s.solido(anca, PRETO, .97)
        s.pelo(anca, lambda x, y: 90 - sx * (30 if y < 680 else 5), 150, 34, 2.3, cor_brilho, .47)
        s.linha(X([(420, 566), (464, 604), (490, 668), (490, 738), (462, 790)]), 4.5, BRANCO, .7)
        pe = X([(382, 792), (420, 776), (468, 782), (492, 806), (486, 828), (440, 834), (392, 832), (374, 814)])
        s.apaga(pe); s.esfrega(pe, BRANCO, .72, 5, 2); s.pelo(pe, lambda x, y: 90 - sx * 60, 60, 14, 2.6, BRANCO, .8, dentro=s.mask(pe))
        s.linha(X([(388, 790), (420, 776), (468, 782), (492, 806), (486, 828), (440, 835), (392, 832)]), 4, BRANCO, .86)
        for x in (436, 462): s.linha(X([(x, 812), (x + 3, 832)]), 3, PRETO, .95, po=0)
    # tronco preto: ombros descendo do pescoço
    tronco = [(232, 330), (368, 330), (412, 400), (440, 490), (438, 590), (408, 690), (350, 760), (250, 760), (192, 690), (162, 590), (160, 490), (188, 400)]
    s.apaga(tronco); s.solido(tronco, PRETO, .98)
    s.pelo(tronco, lambda x, y: 90 + (x - 300) * -.16, 330, 40, 2.5, cor_brilho, .47)
    for sx in (1, -1):
        X = lambda p: [(300 + sx * (x - 300), y) for x, y in p]
        s.linha(X([(385, 372), (420, 432), (444, 505), (440, 575)]), 4.5, BRANCO, .7)
        s.pelo(X([(400, 400), (436, 470), (444, 560), (425, 600), (412, 500)]), lambda x, y: 90 - sx * 14, 46, 40, 3, '#c7d6d6', .55)
    # patas da frente, brancas, com cotovelo e punho
    for sx in (-1, 1):
        X = lambda p: [(300 + sx * (x - 300), y) for x, y in p]
        perna = X([(312, 560), (382, 560), (388, 640), (376, 705), (372, 760), (388, 800), (396, 826), (376, 842), (330, 842), (312, 826), (318, 770), (314, 690)])
        s.apaga(perna); s.solido(perna, '#2a4744', .9); s.esfrega(perna, BRANCO, .80, 88, 2.2)
        s.pelo(perna, lambda x, y: 91, 130, 28, 2.8, BRANCO, .85, dentro=s.mask(perna))
        s.pelo(X([(360, 570), (392, 570), (390, 660), (376, 720), (366, 690)]), lambda x, y: 95 - sx * 6, 40, 30, 3, '#9db4b2', .75)
        s.linha(X([(388, 600), (386, 660), (374, 710), (372, 760), (390, 800), (398, 826), (376, 843), (330, 843), (311, 826), (317, 770), (313, 700)]), 4.6, BRANCO, .9)
        for x in (338, 362): s.linha(X([(x, 814), (x - 1, 840)]), 3.2, PRETO, .95, po=0)
    # peito: a gola branca e farta da raça, em mechas
    peito = [(222, 372), (300, 350), (378, 372), (402, 440), (392, 520), (366, 590), (330, 640), (300, 662), (270, 640), (234, 590), (208, 520), (198, 440)]
    s.apaga(peito); s.solido(peito, '#2a4744', .95); s.esfrega(peito, BRANCO, .72, 90, 3)
    d = lambda x, y: 90 - (x - 300) * .32
    s.pelo(peito, d, 330, 52, 3.4, BRANCO, .84); s.pelo([(230, 380), (370, 380), (384, 470), (340, 600), (300, 640), (260, 600), (216, 470)], d, 95, 44, 2.8, '#86a09e', .72)
    s.pelo(peito, d, 120, 40, 2.6, BRANCO, .95)

def cabeca(s, humor='normal', cor_brilho=PELO):
    s.gira(-5, 300, 345, k=1.13)
    baixa = humor == 'preocupa'
    # orelha em pé (à esquerda de quem olha)
    o1 = [(214, 196), (190, 150), (176, 92), (186, 52), (204, 50), (246, 88), (278, 140), (284, 176)] if not baixa else [(262, 160), (222, 142), (170, 142), (122, 160), (92, 190), (98, 206), (140, 214), (184, 222), (214, 236)]
    s.apaga(o1); s.solido(o1, PRETO, .98); s.pelo(o1, lambda x, y: -112 if not baixa else 190, 46, 28, 2.4, cor_brilho, .5)
    if not baixa:
        dentro = [(216, 176), (200, 132), (194, 86), (228, 112), (252, 156)]; s.esfrega(dentro, CORAL, .55, 60, 2.5); s.pelo(dentro, lambda x, y: -104, 16, 34, 2.4, BRANCO, .75)
    s.linha(o1[:-1] if baixa else [(210, 192), (188, 148), (175, 92), (186, 51), (205, 50), (247, 88), (279, 140)], 4.6, BRANCO, .86)
    # orelha dobrada: base erguida e a ponta caindo para a frente
    o2 = [(318, 172), (334, 128), (366, 98), (398, 96), (426, 124), (452, 168), (462, 204), (440, 208), (414, 196), (394, 208)] if not baixa else [(338, 160), (378, 142), (430, 142), (478, 160), (508, 190), (502, 206), (460, 214), (416, 222), (386, 236)]
    s.apaga(o2); s.solido(o2, PRETO, .98); s.pelo(o2, lambda x, y: 50 if not baixa else -10, 46, 28, 2.4, cor_brilho, .5)
    s.linha(o2[:-1] + ([(396, 204)] if not baixa else []), 4.6, BRANCO, .86)
    if not baixa: s.linha([(352, 132), (380, 124), (408, 138), (424, 158)], 3.2, '#b9cbcb', .62)
    # crânio e bochechas
    cr = [(300, 142), (352, 150), (396, 184), (418, 236), (414, 292), (394, 336), (356, 374), (300, 392), (244, 374), (206, 336), (186, 292), (182, 236), (204, 184), (248, 150)]
    s.apaga(cr); s.solido(cr, PRETO, .98)
    campo = lambda x, y: math.degrees(math.atan2(y - 215, x - 300)) if abs(x - 300) > 30 else (-90 if y < 200 else 90)
    s.pelo(cr, campo, 210, 26, 2.3, cor_brilho, .48)
    for sx in (1, -1):  # franja das bochechas
        X = lambda p: [(300 + sx * (x - 300), y) for x, y in p]
        s.pelo(X([(392, 250), (420, 250), (418, 310), (388, 352), (372, 340)]), lambda x, y: 90 - sx * 38, 42, 36, 3, '#c7d6d6', .6)
        s.linha(X([(398, 190), (420, 238), (417, 290)]), 4.4, BRANCO, .74)
    s.linha([(284, 146), (300, 142), (330, 145)], 4, BRANCO, .7)
    # lista branca da testa e focinho
    lista = [(300, 138), (314, 170), (313, 215), (320, 256), (352, 290), (364, 326), (350, 362), (300, 384), (250, 362), (236, 326), (248, 290), (280, 256), (287, 215), (286, 170)]
    s.apaga(lista); s.solido(lista, '#2a4744', .95); s.esfrega(lista, BRANCO, .82, 90, 1.8)
    s.pelo(lista, lambda x, y: -90 + (x - 300) * .5 if y < 262 else math.degrees(math.atan2(y - 292, x - 300)), 210, 18, 2.6, BRANCO, .88)
    for sx in (1, -1):  # sombra dos lados do focinho e pintinhas dos bigodes
        X = lambda p: [(300 + sx * (x - 300), y) for x, y in p]
        s.pelo(X([(326, 268), (350, 292), (362, 326), (346, 330), (330, 300)]), lambda x, y: 70, 16, 18, 2.4, '#8aa3a1', .7)
        for x, y in ((330, 330), (342, 338), (334, 346)): s.linha([(300 + sx * (x - 300), y), (301 + sx * (x - 300), y + 1)], 3, PRETO, .95, po=0)
        for a, b in (((346, 334), (402, 324)), ((346, 344), (400, 350))): s.linha(X([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 4), b]), 1.8, BRANCO, .7, po=0)
    # olhos âmbar, atentos: o "olho" da border collie
    for sx in (-1, 1):
        cx, cy = 300 + sx * 58, 240; X = lambda p: [(cx + sx * x, cy + y) for x, y in p]
        if humor == 'pisca': s.linha(X([(-23, 2), (-6, 11), (12, 9), (24, -4)]), 5, BRANCO, .95); continue
        if humor == 'feliz': s.linha(X([(-23, 7), (-12, -8), (4, -11), (18, -3), (25, 9)]), 6, BRANCO, .98); continue
        olho = X([(-25, 5), (-12, -13), (6, -17), (22, -8), (27, 1), (14, 14), (-6, 16)])
        s.solido(olho, '#070d0d'); iris = [(cx + 16.5 * math.cos(a), cy + 16 * math.sin(a)) for a in np.linspace(0, 6.28, 14)[:-1]]
        m = s.mask(iris) * s.mask(olho); s.solido(None, AMB, 1, mask=m); s.lado(None, '#f4c56a', .5, 40, .9, mask=m * s.mask([(cx - 20, cy + 1), (cx + 20, cy + 1), (cx + 18, cy + 20), (cx - 18, cy + 20)]))
        s.solido([(cx + 8.6 * math.cos(a), cy + 8.8 * math.sin(a)) for a in np.linspace(0, 6.28, 12)[:-1]], '#050909')
        s.solido([(cx - 6 + 4.6 * math.cos(a), cy - 6 + 4.6 * math.sin(a)) for a in np.linspace(0, 6.28, 10)[:-1]], '#ffffff', 1, .4)
        s.linha(X([(-28, 7), (-13, -14), (6, -19), (23, -10), (31, 0)]), 4, BRANCO, .9, po=.05); s.linha(X([(-20, 12), (-4, 19), (14, 17)]), 2.4, '#b9cbcb', .7, po=0)
    for sx in (-1, 1):  # sobrancelhas: dois toques claros
        cx = 300 + sx * 60; dy = {'preocupa': (-6, 8), 'feliz': (-4, -4)}.get(humor, (2, -2))
        s.linha([(cx - sx * 20, 204 + dy[0]), (cx, 197), (cx + sx * 18, 205 + dy[1])], 4.4, '#c7d6d6', .72)
    # nariz e boca
    nariz = [(300, 276), (324, 277), (333, 289), (325, 304), (308, 314), (292, 314), (275, 304), (267, 289), (276, 277)]
    s.solido(nariz, '#0a1112'); s.linha([(278, 283), (300, 279), (321, 283)], 3.6, '#c7d6d6', .72, po=0)
    for sx in (-1, 1): s.linha([(300 + sx * 11, 297), (300 + sx * 18, 294), (300 + sx * 22, 299)], 3.4, '#4a5e60', .9, po=0)
    if humor == 'feliz':
        boca = [(262, 336), (300, 344), (338, 336), (330, 366), (300, 380), (270, 366)]; s.solido(boca, '#0a1112')
        ling = [(280, 352), (300, 348), (320, 352), (322, 384), (300, 402), (278, 384)]; s.solido(ling, '#c9604d'); s.lado(ling, CORAL, .75, 85); s.linha([(300, 354), (300, 384)], 2.6, '#a8402f', .9, po=0); s.linha(ling, 2.6, '#ffd3c8', .7, fecha=True, po=0)
        s.linha([(300, 314), (300, 340)], 3.6, '#0a1112', .98, po=0); s.linha([(254, 328), (266, 340), (300, 343), (334, 340), (346, 328)], 4, '#0a1112', .98, po=0)
    else:
        s.linha([(300, 314), (300, 334)], 3.6, '#0a1112', .98, po=0)
        d = 6 if humor == 'preocupa' else 0
        s.linha([(256, 334 + d * 2), (272, 346), (290, 345), (300, 334), (310, 345), (328, 346), (344, 334 + d * 2)], 4, '#0a1112', .98, po=0)
    s.gira()

def giz_no_chao(s):
    """pó de giz nas patas e o toco de giz ao lado"""
    for (x, y, w, c) in ((214, 852, 60, BRANCO), (300, 856, 90, BRANCO), (404, 852, 60, BRANCO)): s.esfrega([(x - w, y), (x, y - 9), (x + w, y), (x, y + 9)], c, .34, 0, 5)
    s.solido([(22, 832), (84, 818), (88, 834), (26, 849)], '#e9c14f', .95, solto=True); s.lado([(22, 832), (84, 818), (88, 834), (26, 849)], '#ffe795', .7, -12, solto=True); s.linha([(22, 832), (84, 818), (88, 834), (26, 849)], 2.6, '#fff3c4', .8, fecha=True, reto=True)
def collie(humor='normal', e=2):
    s = Lousa(640, 900, e); s.dy = 26; giz_no_chao(s); corpo(s); cabeca(s, humor); return s
if __name__ == '__main__':
    import sys
    o = sys.argv[1]
    for h in (sys.argv[2:] or ['normal', 'pisca', 'feliz', 'preocupa']): collie(h).salva(f'{o}/collie-{h}.png')
