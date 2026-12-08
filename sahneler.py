# -*- coding: utf-8 -*-
"""
Fethiye Akü illüstrasyon kütüphanesi (v2 — renkli, detaylı).

Her sahne bir fonksiyondur ve tam bir <svg> döndürür (viewBox 600x480).
Gradyan id'leri her çağrıda benzersizdir; aynı sayfada birden çok sahne kullanılabilir.

Kullanım:
    from sahneler import SAHNE
    svg = SAHNE['kis_gece']()
"""
import itertools

_sayac = itertools.count(1)

# ---------------------------------------------------------------- palet
GECE1, GECE2 = '#0b1640', '#2a2f7a'
KAR = '#eef4ff'
KAR_G = '#b9c9ea'
AY = '#ffe9a8'
CAM1, CAM2 = '#bfe6ff', '#5fa8d8'
LASTIK = '#1b1f27'
JANT1, JANT2 = '#f1f4f8', '#8d97a6'
ARTI = '#e53935'
EKSI = '#2f6fe4'
TURUNCU = '#F2892F'
SARI = '#ffd23f'
YESIL1, YESIL2 = '#1f7a5a', '#0f4d39'
TEN = '#f2c7a5'
LAC = '#12203a'


class _G:
    """Benzersiz gradyan/filtre üretici."""
    def __init__(self):
        self.p = 's%d' % next(_sayac)
        self.defs = []

    def lin(self, ad, renkler, x1=0, y1=0, x2=0, y2=1):
        stops = ''.join('<stop offset="%s" stop-color="%s"%s/>' % (
            o, c, '' if op is None else ' stop-opacity="%s"' % op) for o, c, op in
            [(r + (None,))[:3] for r in renkler])
        self.defs.append('<linearGradient id="%s%s" x1="%s" y1="%s" x2="%s" y2="%s">%s</linearGradient>'
                         % (self.p, ad, x1, y1, x2, y2, stops))
        return 'url(#%s%s)' % (self.p, ad)

    def rad(self, ad, renkler, cx=.5, cy=.5, r=.5):
        stops = ''.join('<stop offset="%s" stop-color="%s"%s/>' % (
            o, c, '' if op is None else ' stop-opacity="%s"' % op) for o, c, op in
            [(r_ + (None,))[:3] for r_ in renkler])
        self.defs.append('<radialGradient id="%s%s" cx="%s" cy="%s" r="%s">%s</radialGradient>'
                         % (self.p, ad, cx, cy, r, stops))
        return 'url(#%s%s)' % (self.p, ad)

    def svg(self, govde, vb='0 0 600 480'):
        return ('<svg viewBox="%s" fill="none" xmlns="http://www.w3.org/2000/svg"><defs>%s</defs>%s</svg>'
                % (vb, ''.join(self.defs), govde))


# ---------------------------------------------------------------- parçalar
def _kar_tanesi(x, y, s=1.0, op=.8, renk='#fff'):
    r = 8 * s
    return ('<g stroke="%s" stroke-width="%.1f" stroke-linecap="round" opacity="%.2f">'
            '<path d="M%.1f %.1fv%.1f M%.1f %.1fh%.1f M%.1f %.1fl%.1f %.1f M%.1f %.1fl%.1f %.1f"/></g>'
            % (renk, 2.4 * s, op, x, y - r, 2 * r, x - r, y, 2 * r,
               x - r * .7, y - r * .7, 1.4 * r, 1.4 * r, x + r * .7, y - r * .7, -1.4 * r, 1.4 * r))


def _yildiz(x, y, s=1.0, op=.9):
    return ('<path d="M%.1f %.1f l%.1f %.1f l%.1f %.1f l%.1f %.1f z" fill="#fff" opacity="%.2f"/>'
            % (x, y - 5 * s, 1.6 * s, 3.4 * s, 3.4 * s, 1.6 * s, -5 * s, 0, op)) + \
           ('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#fff" opacity="%.2f"/>' % (x, y, 1.6 * s, op))


def _cam(g, x, y, s=1.0, kar=True):
    """Karlı çam ağacı"""
    gr = g.lin('cam%d' % int(x), [(0, YESIL1), (1, YESIL2)])
    t = ('<g transform="translate(%s %s) scale(%s)">'
         '<rect x="-7" y="70" width="14" height="22" rx="3" fill="#5b3b25"/>'
         '<path d="M0 -20 L36 30 H18 L46 70 H-46 L-18 30 H-36 Z" fill="%s"/>' % (x, y, s, gr))
    if kar:
        t += ('<path d="M0 -20 L14 0 Q6 6 0 2 Q-6 6 -14 0 Z" fill="%s"/>'
              '<path d="M-24 30 Q-10 38 0 32 Q10 38 24 30 L18 30 Q8 34 0 30 Q-8 34 -18 30 Z" fill="%s" opacity=".9"/>'
              '<path d="M-40 66 Q-20 74 0 68 Q20 74 40 66 L46 70 H-46 Z" fill="%s" opacity=".9"/>' % (KAR, KAR, KAR))
    return t + '</g>'


def _araba(g, x, y, s=1.0, govde=('#e8553a', '#b83221'), kar=True, far=True, kaput=False):
    gv = g.lin('arb%d' % int(x), [(0, govde[0]), (1, govde[1])])
    cm = g.lin('arc%d' % int(x), [(0, CAM1), (1, CAM2)])
    jn = g.rad('arj%d' % int(x), [(0, JANT1), (1, JANT2)])
    t = ['<g transform="translate(%s %s) scale(%s)">' % (x, y, s)]
    t.append('<ellipse cx="200" cy="232" rx="196" ry="14" fill="#000" opacity=".35"/>')
    if far:
        fg = g.lin('far%d' % int(x), [(0, '#fff6c8', .85), (1, '#fff6c8', 0)], 0, 0, 1, 0)
        t.append('<path d="M392 168 L560 140 L560 214 L392 186 Z" fill="%s"/>' % fg)
    t.append('<path d="M8 210 L8 166 Q8 148 28 146 L98 140 L150 92 Q162 80 180 80 L262 80 Q278 80 286 92 '
             'L320 140 L382 148 Q398 152 398 170 L398 210 Z" fill="%s"/>' % gv)
    t.append('<path d="M14 150 L392 154" stroke="#fff" stroke-opacity=".25" stroke-width="3"/>')
    t.append('<path d="M164 94 L238 94 L238 140 L126 140 Z" fill="%s"/>' % cm)
    t.append('<path d="M250 94 L266 94 Q276 94 281 102 L304 140 L250 140 Z" fill="%s"/>' % cm)
    t.append('<path d="M170 100 L190 100 L160 136 L142 136 Z" fill="#fff" opacity=".35"/>')
    t.append('<path d="M244 90 V206" stroke="#000" stroke-opacity=".18" stroke-width="3"/>')
    t.append('<path d="M150 146 V206" stroke="#000" stroke-opacity=".18" stroke-width="3"/>')
    t.append('<rect x="196" y="160" width="26" height="6" rx="3" fill="#fff" opacity=".7"/>')
    t.append('<rect x="372" y="160" width="24" height="16" rx="5" fill="#fff6c8"/>')
    t.append('<rect x="8" y="160" width="14" height="16" rx="4" fill="#ff4d4d"/>')
    if kaput:
        t.append('<path d="M320 140 L398 150 L420 60 Q422 48 410 46 L360 40 Z" fill="%s" stroke="#000" '
                 'stroke-opacity=".25" stroke-width="3"/>' % gv)
    if kar:
        t.append('<path d="M150 92 Q178 74 214 80 Q250 72 286 92 Q262 86 240 88 Q210 82 180 88 Q164 90 150 92 Z" fill="%s"/>' % KAR)
        t.append('<path d="M8 160 Q30 150 60 152 L98 146 L96 152 Q60 156 30 158 Z" fill="%s" opacity=".9"/>' % KAR)
        t.append('<g stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".8">'
                 '<path d="M170 104l8 8M184 102l-5 11M200 108l7 7M136 130l10 -5M262 104l6 9M272 124l9 -3"/></g>')
    for cx in (92, 318):
        t.append('<circle cx="%d" cy="210" r="38" fill="%s"/><circle cx="%d" cy="210" r="22" fill="%s"/>'
                 '<circle cx="%d" cy="210" r="7" fill="#5d6675"/>' % (cx, LASTIK, cx, jn, cx))
        for a in range(0, 360, 72):
            import math
            t.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#6b7380" stroke-width="3"/>' % (
                cx + 8 * math.cos(math.radians(a)), 210 + 8 * math.sin(math.radians(a)),
                cx + 19 * math.cos(math.radians(a)), 210 + 19 * math.sin(math.radians(a))))
    t.append('</g>')
    return ''.join(t)


def _aku(g, x, y, w=220, h=160, buz=False, sicak=False, seviye=None, etiket='12V'):
    gv = g.lin('ak%d' % int(x), [(0, '#3a4150'), (1, '#161a22')])
    ust = g.lin('aku%d' % int(x), [(0, '#4b5364'), (1, '#262b36')])
    t = ['<g transform="translate(%s %s)">' % (x, y)]
    t.append('<ellipse cx="%d" cy="%d" rx="%d" ry="12" fill="#000" opacity=".35"/>' % (w / 2, h + 8, w * .55))
    if sicak:
        sg = g.rad('aks%d' % int(x), [(0, '#ff5a1f', .55), (1, '#ff5a1f', 0)])
        t.append('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="%s"/>' % (w / 2, h / 2, w * .9, h * .9, sg))
    # kutuplar
    t.append('<rect x="%d" y="-22" width="34" height="26" rx="5" fill="%s"/>' % (w * .14, ARTI))
    t.append('<rect x="%d" y="-22" width="34" height="26" rx="5" fill="%s"/>' % (w * .72, EKSI))
    t.append('<text x="%d" y="-30" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="30" fill="%s">+</text>' % (w * .14 + 17, ARTI))
    t.append('<text x="%d" y="-30" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="34" fill="%s">−</text>' % (w * .72 + 17, EKSI))
    t.append('<rect x="0" y="0" width="%d" height="%d" rx="14" fill="%s"/>' % (w, h, gv))
    t.append('<rect x="0" y="0" width="%d" height="30" rx="14" fill="%s"/>' % (w, ust))
    t.append('<rect x="8" y="6" width="%d" height="4" rx="2" fill="#fff" opacity=".18"/>' % (w - 16))
    t.append('<rect x="18" y="%d" width="%d" height="%d" rx="8" fill="%s"/>' % (h * .36, w - 36, h * .36, TURUNCU))
    t.append('<text x="%d" y="%d" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="%d" fill="#fff">%s</text>'
             % (w / 2, h * .36 + h * .36 * .74, h * .3, etiket))
    if seviye is not None:
        for i in range(4):
            c = ('#3ddc84' if seviye >= 3 else (SARI if seviye == 2 else '#ff5252')) if i < seviye else 'rgba(255,255,255,.12)'
            t.append('<rect x="%d" y="%d" width="%d" height="10" rx="4" fill="%s"/>' % (24 + i * (w - 48) / 4, h * .82, (w - 48) / 4 - 8, c))
    if buz:
        t.append('<path d="M0 30 Q%d 22 %d 30 L%d 44 Q%d 38 0 44 Z" fill="%s" opacity=".85"/>' % (w / 2, w, w, w / 2, KAR))
        for i, xx in enumerate(range(16, w - 10, 24)):
            L = 16 + (i % 3) * 10
            t.append('<path d="M%d 42 L%d %d L%d 42 Z" fill="%s" opacity=".9"/>' % (xx, xx + 5, 42 + L, xx + 10, KAR))
        t.append('<path d="M-6 0 Q%d -14 %d 0 L%d 6 Q%d -6 -6 6 Z" fill="%s"/>' % (w / 2, w + 6, w + 6, w / 2, KAR))
    if sicak:
        for i, xx in enumerate((w * .25, w * .5, w * .75)):
            t.append('<path d="M%d -40 q-10 -14 0 -28 q10 -14 0 -28" stroke="#ff7a2f" stroke-width="5" '
                     'stroke-linecap="round" opacity=".8"/>' % xx)
    t.append('</g>')
    return ''.join(t)


def _termometre(g, x, y, seviye=.2, soguk=True, yazi=None):
    renk = '#4fc3f7' if soguk else '#ff3d3d'
    cv = g.lin('tc%d' % int(x), [(0, '#ffffff', .95), (1, '#dfe8f5', .95)], 0, 0, 1, 0)
    H = 190
    t = ['<g transform="translate(%s %s)">' % (x, y)]
    t.append('<rect x="-22" y="0" width="44" height="%d" rx="22" fill="%s" stroke="#fff" stroke-width="3"/>' % (H, cv))
    t.append('<circle cx="0" cy="%d" r="34" fill="%s" stroke="#fff" stroke-width="4"/>' % (H + 14, renk))
    hh = (H - 30) * seviye
    t.append('<rect x="-9" y="%d" width="18" height="%d" rx="9" fill="%s"/>' % (H - hh, hh + 20, renk))
    for i in range(6):
        t.append('<line x1="26" y1="%d" x2="%d" y2="%d" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".8"/>'
                 % (24 + i * 28, 40 if i % 2 == 0 else 34, 24 + i * 28))
    t.append('<circle cx="-8" cy="%d" r="9" fill="#fff" opacity=".55"/>' % (H + 4))
    if yazi:
        t.append('<g transform="translate(0 -46)"><rect x="-58" y="-34" width="116" height="56" rx="16" fill="%s"/>'
                 '<text x="0" y="8" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="40" fill="#fff">%s</text></g>'
                 % (renk if not soguk else '#1e88e5', yazi))
    t.append('</g>')
    return ''.join(t)


def _usta(g, x, y, s=1.0):
    tulum = g.lin('tu%d' % int(x), [(0, '#ff9a3c'), (1, '#e06a12')])
    t = ['<g transform="translate(%s %s) scale(%s)">' % (x, y, s)]
    t.append('<ellipse cx="0" cy="250" rx="80" ry="12" fill="#000" opacity=".35"/>')
    t.append('<rect x="-34" y="150" width="28" height="96" rx="12" fill="#264a8a"/>')
    t.append('<rect x="6" y="150" width="28" height="96" rx="12" fill="#264a8a"/>')
    t.append('<rect x="-40" y="238" width="38" height="16" rx="8" fill="#2b2b2b"/><rect x="2" y="238" width="38" height="16" rx="8" fill="#2b2b2b"/>')
    t.append('<path d="M-46 64 Q-46 44 -20 42 H20 Q46 44 46 64 L50 160 Q50 172 38 172 H-38 Q-50 172 -50 160 Z" fill="%s"/>' % tulum)
    t.append('<path d="M-22 46 L-16 120 M22 46 L16 120" stroke="#264a8a" stroke-width="8" stroke-linecap="round"/>')
    t.append('<rect x="-18" y="96" width="36" height="26" rx="5" fill="#fff" opacity=".9"/>'
             '<path d="M-8 100 L-14 112 H-4 L-8 122 L6 106 H-4 Z" fill="%s"/>' % TURUNCU)
    t.append('<path d="M-44 70 Q-80 100 -70 140" stroke="%s" stroke-width="22" stroke-linecap="round" fill="none"/>' % tulum)
    t.append('<path d="M44 70 Q90 90 96 60" stroke="%s" stroke-width="22" stroke-linecap="round" fill="none"/>' % tulum)
    t.append('<circle cx="-70" cy="146" r="13" fill="%s"/>' % TEN)
    t.append('<circle cx="98" cy="54" r="13" fill="%s"/>' % TEN)
    # anahtar
    t.append('<g transform="translate(98 54) rotate(-35)"><rect x="-5" y="-60" width="10" height="56" rx="4" fill="#cfd6df"/>'
             '<path d="M-14 -72 a14 14 0 1 1 28 0 l-8 0 l0 -8 l-12 0 l0 8 z" fill="#cfd6df"/></g>')
    t.append('<rect x="-10" y="30" width="20" height="16" fill="%s"/>' % TEN)
    t.append('<circle cx="0" cy="8" r="30" fill="%s"/>' % TEN)
    t.append('<circle cx="-10" cy="6" r="3.5" fill="#2b2b2b"/><circle cx="10" cy="6" r="3.5" fill="#2b2b2b"/>')
    t.append('<path d="M-9 20 Q0 27 9 20" stroke="#8a4b2a" stroke-width="3.5" stroke-linecap="round" fill="none"/>')
    t.append('<path d="M-32 0 Q-32 -30 0 -30 Q32 -30 32 0 Z" fill="%s"/>' % LAC)
    t.append('<path d="M28 -2 L56 2 Q60 6 54 8 L28 6 Z" fill="%s"/>' % LAC)
    t.append('<circle cx="0" cy="-16" r="6" fill="%s"/>' % TURUNCU)
    t.append('</g>')
    return ''.join(t)


def _gunes(g, x, y, r=60):
    gl = g.rad('gn%d' % int(x), [(0, '#fff3a0'), (.5, SARI), (1, '#ffb020')])
    hl = g.rad('gh%d' % int(x), [(0, '#ffd23f', .55), (1, '#ffd23f', 0)])
    import math
    t = ['<circle cx="%d" cy="%d" r="%d" fill="%s"/>' % (x, y, r * 2.2, hl)]
    for a in range(0, 360, 30):
        t.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="10" stroke-linecap="round"/>' % (
            x + (r + 16) * math.cos(math.radians(a)), y + (r + 16) * math.sin(math.radians(a)),
            x + (r + 40) * math.cos(math.radians(a)), y + (r + 40) * math.sin(math.radians(a)), SARI))
    t.append('<circle cx="%d" cy="%d" r="%d" fill="%s"/>' % (x, y, r, gl))
    return ''.join(t)


def _gece_gok(g):
    gk = g.lin('gok', [(0, GECE1), (1, GECE2)])
    ay = g.rad('ay', [(0, AY, .9), (1, AY, 0)])
    t = ['<rect width="600" height="480" rx="36" fill="%s"/>' % gk]
    t.append('<circle cx="300" cy="70" r="80" fill="%s"/>' % ay)
    t.append('<circle cx="300" cy="70" r="34" fill="%s"/><circle cx="314" cy="60" r="30" fill="%s" opacity=".9"/>' % (AY, GECE1))
    for x, yy, s in ((60, 60, 1), (150, 34, .7), (210, 110, .9), (420, 36, .6), (560, 60, .8), (40, 150, .6), (390, 120, .5)):
        t.append(_yildiz(x, yy, s))
    return ''.join(t)


def _karli_zemin(g, y=380):
    zg = g.lin('zm', [(0, KAR), (1, KAR_G)])
    return ('<path d="M0 %d Q150 %d 300 %d T600 %d V480 H0 Z" fill="%s"/>' % (y, y - 18, y, y - 10, zg) +
            '<path d="M0 %d Q150 %d 300 %d T600 %d" stroke="#fff" stroke-width="4" opacity=".7"/>' % (y, y - 18, y, y - 10))


# ================================================================ SAHNELER
def kis_gece():
    """Karlı gece, buzlanmış araba, termometre"""
    g = _G()
    t = [_gece_gok(g)]
    t.append(_cam(g, 70, 250, 1.3)); t.append(_cam(g, 460, 268, 1.0)); t.append(_cam(g, 150, 290, .8))
    t.append(_karli_zemin(g, 372))
    t.append(_araba(g, 70, 168, 1.0, govde=('#e8553a', '#b83221'), kar=True, far=False))
    t.append(_termometre(g, 548, 186, seviye=.15, soguk=True, yazi='−3°'))
    for x, yy, s in ((100, 120, 1), (230, 40, .8), (330, 150, 1.1), (420, 210, .7), (30, 330, .8), (480, 320, .9), (260, 220, .6)):
        t.append(_kar_tanesi(x, yy, s))
    return g.svg(''.join(t))


def aku_soguk():
    """Buz tutmuş akü + düşük seviye + termometre"""
    g = _G()
    bg = g.lin('bg', [(0, '#16336b'), (1, '#0c1d45')])
    t = ['<rect width="600" height="480" rx="36" fill="%s"/>' % bg]
    t.append('<circle cx="300" cy="250" r="200" fill="#4fc3f7" opacity=".08"/>')
    t.append(_aku(g, 170, 200, 260, 180, buz=True, seviye=1, etiket='12V'))
    t.append(_termometre(g, 92, 150, seviye=.12, soguk=True, yazi='−5°'))
    for x, yy, s in ((470, 80, 1.3), (540, 200, .9), (420, 140, .7), (60, 60, .8), (250, 70, 1), (520, 380, .8), (350, 110, .6)):
        t.append(_kar_tanesi(x, yy, s, .9))
    t.append('<g transform="translate(470 300)"><circle r="54" fill="#ff5252"/>'
             '<path d="M-22 -18 L22 18 M22 -18 L-22 18" stroke="#fff" stroke-width="10" stroke-linecap="round"/></g>')
    return g.svg(''.join(t))


def motor_zorlaniyor():
    """Kaputu açık araba, motorda zorlanma çizgileri, düşük akü"""
    g = _G()
    bg = g.lin('bg', [(0, '#2b1d5c'), (1, '#121a3f')])
    t = ['<rect width="600" height="480" rx="36" fill="%s"/>' % bg]
    t.append('<path d="M0 400 H600 V480 H0 Z" fill="#0b1029" opacity=".6"/>')
    t.append(_araba(g, 40, 200, 1.0, govde=('#2fb5a8', '#16756c'), kar=False, far=False, kaput=True))
    # zorlanma çizgileri
    for i, (xx, yy, rot) in enumerate(((470, 150, -20), (500, 200, 0), (480, 250, 20))):
        t.append('<path d="M%d %d l50 0" stroke="%s" stroke-width="9" stroke-linecap="round" transform="rotate(%d %d %d)"/>'
                 % (xx, yy, SARI, rot, xx, yy))
    t.append('<g transform="translate(420 40)"><rect x="0" y="0" width="150" height="88" rx="20" fill="#fff"/>'
             '<path d="M30 88 L22 112 L56 88" fill="#fff"/>'
             '<text x="75" y="58" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="40" fill="%s">IIIIIH…</text></g>' % LAC)
    return g.svg(''.join(t))


def yaz_sicak():
    """Güneş altında ısınan akü"""
    g = _G()
    bg = g.lin('bg', [(0, '#ffb347'), (1, '#ff6a3d')])
    t = ['<rect width="600" height="480" rx="36" fill="%s"/>' % bg]
    t.append(_gunes(g, 470, 110, 58))
    t.append('<path d="M0 400 Q150 384 300 400 T600 396 V480 H0 Z" fill="#e8743a"/>')
    t.append(_aku(g, 120, 220, 260, 170, sicak=True, seviye=2, etiket='12V'))
    t.append(_termometre(g, 470, 230, seviye=.9, soguk=False, yazi='+40°'))
    return g.svg(''.join(t))


def usta_aku():
    """Elinde akü ile gülümseyen usta + Fethiye Akü servis"""
    g = _G()
    bg = g.lin('bg', [(0, '#1d3c78'), (1, '#0f1f45')])
    t = ['<rect width="600" height="480" rx="36" fill="%s"/>' % bg]
    t.append('<circle cx="300" cy="230" r="190" fill="%s" opacity=".12"/>' % TURUNCU)
    t.append('<path d="M0 420 H600 V480 H0 Z" fill="#0a1530"/>')
    t.append(_usta(g, 220, 150, 1.0))
    t.append(_aku(g, 330, 270, 170, 124, seviye=4, etiket='12V'))
    t.append('<g transform="translate(470 70)"><circle r="46" fill="#3ddc84"/>'
             '<path d="M-20 0 L-6 14 L22 -14" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" fill="none"/></g>')
    return g.svg(''.join(t))


def takviye_v2():
    """İki akü, numaralı takviye sırası"""
    g = _G()
    bg = g.lin('bg', [(0, '#0f2a5c'), (1, '#0a1838')])
    t = ['<rect width="600" height="480" rx="36" fill="%s"/>' % bg]
    t.append(_aku(g, 40, 250, 200, 140, seviye=0, etiket='BOŞ'))
    t.append(_aku(g, 360, 250, 200, 140, seviye=4, etiket='DOLU'))
    t.append('<path d="M85 226 C120 90, 380 90, 405 226" stroke="%s" stroke-width="14" stroke-linecap="round"/>' % ARTI)
    t.append('<path d="M519 226 C540 140, 360 150, 300 200 S 250 330, 270 360" stroke="#2b2f38" stroke-width="14" stroke-linecap="round"/>')
    t.append('<path d="M519 226 C540 140, 360 150, 300 200 S 250 330, 270 360" stroke="#5b6475" stroke-width="5" stroke-linecap="round"/>')
    t.append('<g transform="translate(270 366)"><path d="M0 0 v18 M-22 18 h44 M-14 28 h28 M-6 38 h12" stroke="#fff" stroke-width="5" stroke-linecap="round"/></g>')
    for n, (x, y) in enumerate(((85, 214), (405, 214), (519, 214), (270, 356)), 1):
        t.append('<circle cx="%d" cy="%d" r="26" fill="%s" stroke="#fff" stroke-width="4"/>'
                 '<text x="%d" y="%d" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="32" fill="%s">%d</text>'
                 % (x, y - 40, SARI, x, y - 29, LAC, n))
    return g.svg(''.join(t))


def multimetre_v2():
    g = _G()
    bg = g.lin('bg', [(0, '#123d3a'), (1, '#0a2422')])
    gv = g.lin('mm', [(0, '#ffcf33'), (1, '#f5a400')])
    ek = g.lin('ek', [(0, '#c8f7d6'), (1, '#9fe0b4')])
    t = ['<rect width="600" height="480" rx="36" fill="%s"/>' % bg]
    t.append(_aku(g, 320, 250, 230, 150, seviye=4, etiket='12V'))
    t.append('<g transform="translate(50 50)"><rect x="0" y="0" width="210" height="340" rx="30" fill="%s"/>'
             '<rect x="14" y="14" width="182" height="312" rx="22" fill="#262b36"/>'
             '<rect x="32" y="34" width="146" height="90" rx="10" fill="%s"/>'
             '<text x="105" y="102" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="62" fill="#1b3a2a">12,6</text>'
             '<text x="170" y="116" text-anchor="end" font-family="Barlow Condensed" font-weight="700" font-size="20" fill="#1b3a2a">V</text>'
             '<circle cx="105" cy="206" r="54" fill="#3a4150" stroke="#cfd6df" stroke-width="6"/>'
             '<path d="M105 206 L140 170" stroke="%s" stroke-width="10" stroke-linecap="round"/>'
             '<circle cx="105" cy="206" r="11" fill="#cfd6df"/>'
             '<circle cx="66" cy="292" r="15" fill="#1b1f27" stroke="%s" stroke-width="5"/>'
             '<circle cx="144" cy="292" r="15" fill="#1b1f27" stroke="#1b1f27" stroke-width="5"/></g>'
             % (gv, ek, TURUNCU, ARTI))
    t.append('<path d="M194 342 C260 430, 330 170, 365 226" stroke="%s" stroke-width="9" stroke-linecap="round"/>' % ARTI)
    t.append('<path d="M116 342 C170 470, 540 150, 510 226" stroke="#1b1f27" stroke-width="9" stroke-linecap="round"/>')
    t.append('<path d="M116 342 C170 470, 540 150, 510 226" stroke="#4b5364" stroke-width="3" stroke-linecap="round"/>')
    return g.svg(''.join(t))


SAHNE = {
    'kis_gece': kis_gece,
    'aku_soguk': aku_soguk,
    'motor_zorlaniyor': motor_zorlaniyor,
    'yaz_sicak': yaz_sicak,
    'usta_aku': usta_aku,
    'takviye': takviye_v2,
    'multimetre': multimetre_v2,
    # eski adlar -> yeni sahneler
    'kis_aku': kis_gece,
    'usta': usta_aku,
}
