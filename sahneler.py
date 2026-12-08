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



# ---------------------------------------------------------------- ek parçalar (v3)
def _bulut(x, y, s=1.0, op=.95, renk='#ffffff'):
    return ('<g transform="translate(%s %s) scale(%s)" fill="%s" opacity="%s">'
            '<ellipse cx="0" cy="0" rx="40" ry="22"/><ellipse cx="30" cy="-12" rx="30" ry="24"/>'
            '<ellipse cx="62" cy="2" rx="34" ry="20"/><rect x="-30" y="0" width="120" height="20" rx="10"/></g>'
            % (x, y, s, renk, op))


def _simsek(x, y, s=1.0, renk=SARI):
    return ('<path transform="translate(%s %s) scale(%s)" d="M8 -40 L-18 6 H0 L-8 40 L20 -8 H2 Z" fill="%s" '
            'stroke="#fff" stroke-width="3" stroke-linejoin="round"/>' % (x, y, s, renk))


def _rozet(x, y, r, renk, ic, yazi_renk='#fff', fs=40):
    return ('<g transform="translate(%s %s)"><circle r="%s" fill="%s" stroke="#fff" stroke-width="5"/>'
            '<text y="%d" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="%d" fill="%s">%s</text></g>'
            % (x, y, r, renk, fs * .35, fs, yazi_renk, ic))


def _deniz(g, y=330, d1='#1aa3c9', d2='#06587a'):
    dz = g.lin('dz%d' % y, [(0, d1), (1, d2)])
    t = ['<path d="M0 %d H600 V444 Q600 480 564 480 H36 Q0 480 0 444 Z" fill="%s"/>' % (y, dz)]
    for i, yy in enumerate(range(y + 22, 470, 26)):
        off = (i % 2) * 40
        t.append('<path d="M%d %d q20 -8 40 0 t40 0 M%d %d q20 -8 40 0 t40 0 M%d %d q20 -8 40 0 t40 0" '
                 'stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".35"/>'
                 % (40 + off, yy, 240 + off, yy, 440 + off, yy))
    return ''.join(t)


def _arka(g, c1, c2):
    bg = g.lin('bg', [(0, c1), (1, c2)])
    return '<rect width="600" height="480" rx="36" fill="%s"/>' % bg


# ================================================================ SAHNELER (v3)
def tekne_marin():
    """Fethiye körfezi, gulet, marin akü rozeti"""
    g = _G()
    t = [_arka(g, '#8fdcff', '#e3f6ff')]
    t.append(_gunes(g, 480, 96, 40))
    t.append(_bulut(70, 80, .9)); t.append(_bulut(300, 50, .7, .85))
    t.append('<path d="M0 300 L70 230 L130 260 L210 190 L300 262 L360 232 L440 290 L520 220 L600 270 V340 H0 Z" fill="#3f8f7a"/>')
    t.append('<path d="M0 320 L90 270 L170 300 L260 258 L340 300 L430 276 L520 304 L600 290 V340 H0 Z" fill="#2c6e5e"/>')
    t.append(_deniz(g, 330))
    hl = g.lin('hl', [(0, '#ffffff'), (1, '#d7e3ee')])
    dk = g.lin('dk', [(0, '#c98b4f'), (1, '#8f5a2c')])
    t.append('<g transform="translate(120 228)">'
             '<path d="M0 120 L380 120 L340 172 Q330 182 316 182 L40 182 Q28 182 22 172 Z" fill="%s"/>'
             '<path d="M8 134 L372 134" stroke="#0b5cad" stroke-width="8"/>'
             '<rect x="70" y="92" width="200" height="30" rx="8" fill="%s"/>'
             '<rect x="90" y="98" width="30" height="16" rx="4" fill="#bfe6ff"/><rect x="132" y="98" width="30" height="16" rx="4" fill="#bfe6ff"/>'
             '<rect x="174" y="98" width="30" height="16" rx="4" fill="#bfe6ff"/>'
             '<line x1="190" y1="92" x2="190" y2="-40" stroke="#6b4a2b" stroke-width="7"/>'
             '<path d="M196 -34 L196 84 L300 84 Z" fill="#fff"/><path d="M184 -24 L184 84 L104 84 Z" fill="#ffe7c7"/>'
             '<path d="M190 -40 L222 -32 L190 -24 Z" fill="%s"/></g>' % (hl, dk, TURUNCU))
    t.append('<ellipse cx="310" cy="414" rx="200" ry="10" fill="#fff" opacity=".25"/>')
    t.append('<g transform="translate(470 360)"><rect x="-56" y="-40" width="112" height="80" rx="16" fill="%s" stroke="#fff" stroke-width="5"/>'
             '<path d="M-6 -24 L-20 4 H-2 L-10 26 L16 -6 H-2 Z" fill="#fff"/></g>' % TURUNCU)
    return g.svg(''.join(t))


def karavan():
    """Gün batımında karavan, çatıda güneş paneli, inverter ve ışıklar"""
    g = _G()
    t = [_arka(g, '#4b1d6b', '#ff8a3d')]
    t.append('<circle cx="430" cy="250" r="70" fill="#ffd23f" opacity=".9"/>')
    t.append(_deniz(g, 280, '#7a3f8f', '#2b1440'))
    t.append('<path d="M0 360 Q300 330 600 360 V444 Q600 480 564 480 H36 Q0 480 0 444 Z" fill="#e9b872"/>')
    gv = g.lin('kv', [(0, '#fffaf0'), (1, '#e9dcc5')])
    t.append('<g transform="translate(60 196)">'
             '<path d="M0 150 L0 40 Q0 10 30 10 L300 10 Q340 10 350 50 L362 150 Z" fill="%s"/>'
             '<rect x="0" y="96" width="362" height="16" fill="%s"/>'
             '<rect x="40" y="-14" width="150" height="20" rx="4" fill="#1e3a8a" stroke="#cbd5e1" stroke-width="3"/>'
             '<path d="M78 -14 V6 M116 -14 V6 M154 -14 V6" stroke="#cbd5e1" stroke-width="2"/>'
             '<rect x="30" y="34" width="80" height="48" rx="10" fill="#ffe9a8"/>'
             '<rect x="140" y="34" width="54" height="104" rx="8" fill="#d8c9ad"/><circle cx="184" cy="90" r="4" fill="#6b4a2b"/>'
             '<rect x="222" y="34" width="110" height="48" rx="10" fill="#bfe6ff"/>'
             '<circle cx="270" cy="160" r="30" fill="#1b1f27"/><circle cx="270" cy="160" r="13" fill="#9aa3b0"/>'
             '<rect x="362" y="134" width="40" height="10" rx="5" fill="#555"/></g>' % (gv, TURUNCU))
    t.append('<path d="M60 180 Q160 150 260 176 T470 170" stroke="#2b2b2b" stroke-width="2" fill="none"/>')
    for i, x in enumerate(range(80, 470, 36)):
        yy = 176 - 14 * (1 if (i % 3) else 0.4)
        t.append('<circle cx="%d" cy="%d" r="8" fill="%s"/><circle cx="%d" cy="%d" r="16" fill="%s" opacity=".25"/>'
                 % (x, yy + 8, ['#ffd23f', '#ff6b6b', '#5eead4'][i % 3], x, yy + 8, ['#ffd23f', '#ff6b6b', '#5eead4'][i % 3]))
    t.append('<g transform="translate(478 300)"><rect x="0" y="0" width="86" height="64" rx="12" fill="#12203a" stroke="#fff" stroke-width="4"/>'
             '<path d="M14 32 q10 -18 20 0 t20 0 t20 0" stroke="#5eead4" stroke-width="5" fill="none" stroke-linecap="round"/></g>')
    t.append('<path d="M478 336 Q440 350 424 330" stroke="#2b2b2b" stroke-width="6" fill="none" stroke-linecap="round"/>')
    return g.svg(''.join(t))


def uzun_park():
    """Haftalardır park halinde araç: yapraklar, örümcek ağı, takvim"""
    g = _G()
    t = [_arka(g, '#5f7ea6', '#2c3e5c')]
    t.append('<path d="M0 390 H600 V444 Q600 480 564 480 H36 Q0 480 0 444 Z" fill="#1c2840"/>')
    t.append('<path d="M60 430 H560" stroke="#ffd23f" stroke-width="6" stroke-dasharray="40 30" opacity=".6"/>')
    t.append(_araba(g, 30, 186, 1.0, govde=('#9aa7b8', '#5d6878'), kar=False, far=False))
    for x, y, c, r in ((150, 176, '#e07b2f', 20), (200, 168, '#c9472b', -30), (260, 172, '#f2b134', 40),
                       (330, 214, '#e07b2f', 10), (90, 226, '#c9472b', 60), (380, 222, '#f2b134', -20)):
        t.append('<path transform="translate(%d %d) rotate(%d)" d="M0 -12 Q12 0 0 12 Q-12 0 0 -12 Z" fill="%s"/>' % (x, y, r, c))
    t.append('<g transform="translate(170 290)" stroke="#fff" stroke-width="1.6" opacity=".7" fill="none">'
             '<path d="M0 0 L30 -26 M0 0 L40 0 M0 0 L30 26 M0 0 L0 -36"/><path d="M10 -9 Q18 0 13 9 Q4 14 0 12 M20 -17 Q32 0 25 17 Q8 26 0 24"/></g>')
    t.append('<g transform="translate(436 40)"><rect x="0" y="10" width="130" height="140" rx="14" fill="#fff"/>'
             '<rect x="0" y="10" width="130" height="38" rx="14" fill="#e53935"/><rect x="0" y="34" width="130" height="14" fill="#e53935"/>'
             '<rect x="26" y="0" width="10" height="26" rx="5" fill="#455"/><rect x="94" y="0" width="10" height="26" rx="5" fill="#455"/>'
             '<text x="65" y="112" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="62" fill="#12203a">21</text>'
             '<text x="65" y="138" text-anchor="middle" font-family="Barlow Condensed" font-weight="700" font-size="20" fill="#12203a">GÜN</text></g>')
    t.append('<text x="470" y="250" font-family="Barlow Condensed" font-weight="800" font-size="46" fill="#cfe0ff" opacity=".9">z</text>'
             '<text x="500" y="220" font-family="Barlow Condensed" font-weight="800" font-size="36" fill="#cfe0ff" opacity=".7">z</text>'
             '<text x="524" y="196" font-family="Barlow Condensed" font-weight="800" font-size="28" fill="#cfe0ff" opacity=".5">z</text>')
    return g.svg(''.join(t))


def kisa_yol():
    """Şehir içi kısa yollar: harita, rota, düşük şarj"""
    g = _G()
    t = [_arka(g, '#d9f2e3', '#b8e3c9')]
    for x, y, w, h in ((30, 40, 150, 100), (210, 40, 160, 70), (400, 40, 170, 120), (30, 180, 120, 120),
                       (190, 150, 140, 110), (380, 200, 190, 90), (30, 340, 200, 110), (270, 300, 300, 150)):
        t.append('<rect x="%d" y="%d" width="%d" height="%d" rx="14" fill="#fff" opacity=".7"/>' % (x, y, w, h))
    t.append('<path d="M0 160 H600 M180 0 V480 M360 0 V480 M0 318 H600" stroke="#ffffff" stroke-width="24"/>')
    t.append('<path d="M104 250 C104 160, 250 170, 270 160 S 360 120, 470 120 S 520 260, 470 380" stroke="%s" stroke-width="8" '
             'stroke-dasharray="4 18" stroke-linecap="round" fill="none"/>' % TURUNCU)
    # ev
    t.append('<g transform="translate(64 214)"><path d="M0 40 L40 0 L80 40 V90 H0 Z" fill="#2f6fe4"/>'
             '<path d="M-8 44 L40 -6 L88 44" stroke="#12203a" stroke-width="8" fill="none" stroke-linecap="round"/>'
             '<rect x="30" y="56" width="22" height="34" rx="4" fill="#fff"/></g>')
    # market
    t.append('<g transform="translate(424 330)"><rect x="0" y="16" width="96" height="70" rx="8" fill="#e53935"/>'
             '<path d="M-6 16 h108 l-10 -22 h-88 Z" fill="#ffd23f"/><rect x="34" y="44" width="28" height="42" fill="#fff"/></g>')
    t.append('<g transform="translate(438 90)"><path d="M0 0 C0 -40 64 -40 64 0 C64 26 32 50 32 62 C32 50 0 26 0 0 Z" fill="%s" '
             'stroke="#fff" stroke-width="4"/><circle cx="32" cy="-2" r="12" fill="#fff"/></g>' % TURUNCU)
    t.append('<g transform="translate(220 360)"><rect x="0" y="0" width="140" height="76" rx="16" fill="#12203a"/>'
             '<text x="70" y="52" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="44" fill="#fff">5 dk</text></g>')
    t.append(_aku(g, 236, 196, 120, 84, seviye=1, etiket='12V'))
    return g.svg(''.join(t))


def start_stop():
    """Gösterge paneli: start-stop ışığı ve hız göstergesi"""
    g = _G()
    t = [_arka(g, '#141a2e', '#05070f')]
    t.append('<rect x="30" y="60" width="540" height="300" rx="150" fill="#0b0f1c" stroke="#2c3550" stroke-width="6"/>')
    import math
    for cx in (180, 420):
        t.append('<circle cx="%d" cy="210" r="118" fill="#0f1526" stroke="#38bdf8" stroke-width="5" opacity=".95"/>' % cx)
        for a in range(150, 391, 20):
            r1, r2 = 96, 110
            t.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#cbd5e1" stroke-width="4" stroke-linecap="round"/>' % (
                cx + r1 * math.cos(math.radians(a)), 210 + r1 * math.sin(math.radians(a)),
                cx + r2 * math.cos(math.radians(a)), 210 + r2 * math.sin(math.radians(a))))
    t.append('<path d="M180 210 L120 170" stroke="%s" stroke-width="8" stroke-linecap="round"/><circle cx="180" cy="210" r="12" fill="#fff"/>' % TURUNCU)
    t.append('<text x="180" y="290" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="40" fill="#fff">0</text>')
    t.append('<g transform="translate(420 210)"><circle r="62" fill="#3ddc84" opacity=".18"/>'
             '<path d="M-40 -6 A42 42 0 1 1 -24 30" stroke="#3ddc84" stroke-width="9" fill="none" stroke-linecap="round"/>'
             '<path d="M-52 -14 L-40 6 L-24 -10" stroke="#3ddc84" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
             '<text y="16" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="48" fill="#3ddc84">A</text></g>')
    t.append('<g transform="translate(232 380)"><rect x="0" y="0" width="136" height="64" rx="14" fill="%s"/>'
             '<text x="68" y="46" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="40" fill="#fff">AGM/EFB</text></g>' % TURUNCU)
    return g.svg(''.join(t))


def korozyon():
    """Kutup başında beyaz-yeşil oksit ve tel fırça"""
    g = _G()
    t = [_arka(g, '#1f4d4a', '#0d2725')]
    t.append(_aku(g, 90, 220, 420, 220, seviye=3, etiket='12V'))
    for x, y, r in ((160, 200, 22), (180, 186, 16), (140, 190, 14), (176, 212, 14), (150, 176, 12), (196, 200, 12)):
        t.append('<circle cx="%d" cy="%d" r="%d" fill="#d9f5e6" stroke="#7fd1a8" stroke-width="3"/>' % (x, y, r))
    for x, y in ((150, 184), (172, 196), (186, 178)):
        t.append('<circle cx="%d" cy="%d" r="4" fill="#5fb88b"/>' % (x, y))
    t.append('<g transform="translate(410 120) rotate(30)"><rect x="-12" y="-120" width="24" height="120" rx="10" fill="#b5651d"/>'
             '<rect x="-30" y="0" width="60" height="40" rx="8" fill="#6b7380"/>'
             '<path d="M-26 40 v26 M-16 40 v30 M-6 40 v26 M4 40 v30 M14 40 v26 M24 40 v30" stroke="#cfd6df" stroke-width="4"/></g>')
    t.append('<g transform="translate(410 168)">%s</g>' % _yildiz(0, 0, 3, 1))
    t.append('<g transform="translate(70 70)"><rect width="190" height="64" rx="16" fill="#ffd23f"/>'
             '<text x="95" y="44" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="36" fill="#12203a">OKSİT!</text></g>')
    return g.svg(''.join(t))


def sarj_cihazi():
    """Akıllı şarj cihazı aküyü dolduruyor"""
    g = _G()
    t = [_arka(g, '#0e3b6b', '#071d36')]
    t.append('<circle cx="300" cy="240" r="210" fill="#38bdf8" opacity=".08"/>')
    t.append(_aku(g, 300, 230, 250, 170, seviye=3, etiket='12V'))
    sc = g.lin('sc', [(0, '#ff9a3c'), (1, '#e0661b')])
    t.append('<g transform="translate(40 120)"><rect width="190" height="250" rx="26" fill="%s"/>'
             '<rect x="18" y="20" width="154" height="96" rx="12" fill="#0b1324"/>'
             '<text x="95" y="86" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="58" fill="#3ddc84">%%80</text>'
             '<rect x="24" y="140" width="142" height="16" rx="8" fill="#0b1324"/><rect x="24" y="140" width="112" height="16" rx="8" fill="#3ddc84"/>'
             '<circle cx="60" cy="200" r="16" fill="#fff" opacity=".9"/><circle cx="130" cy="200" r="16" fill="#fff" opacity=".9"/></g>' % sc)
    t.append('<path d="M200 360 C260 420, 300 150, 345 210" stroke="%s" stroke-width="9" stroke-linecap="round" fill="none"/>' % ARTI)
    t.append('<path d="M150 370 C200 470, 560 150, 500 210" stroke="#1b1f27" stroke-width="9" stroke-linecap="round" fill="none"/>')
    t.append(_simsek(424, 120, 1.3))
    return g.svg(''.join(t))


def yagmur_silecek():
    """İçeriden ön cam: yağmur, silecek ve şehir ışıkları"""
    g = _G()
    t = [_arka(g, '#1b2a4a', '#0a1022')]
    for x, y, r, c in ((90, 120, 40, '#ff8a3d'), (220, 90, 30, '#ffd23f'), (380, 130, 46, '#38bdf8'), (510, 100, 34, '#ff6b6b'),
                       (160, 220, 26, '#5eead4'), (460, 220, 30, '#ffd23f'), (300, 180, 22, '#ff8a3d')):
        t.append('<circle cx="%d" cy="%d" r="%d" fill="%s" opacity=".35"/>' % (x, y, r, c))
    t.append('<path d="M300 400 L30 400 A270 270 0 0 1 570 400 Z" fill="#9fd8ff" opacity=".18"/>')
    import random
    rnd = random.Random(7)
    for _ in range(70):
        x, y = rnd.randint(20, 580), rnd.randint(30, 380)
        if (x - 300) ** 2 + (y - 400) ** 2 < 260 ** 2 and y < 400 and x > 300:
            continue
        r = rnd.randint(4, 10)
        t.append('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="#dff3ff" opacity=".75"/>'
                 '<ellipse cx="%d" cy="%d" rx="%.1f" ry="%.1f" fill="#fff"/>' % (x, y, r, r * 1.3, x - r * .3, y - r * .4, r * .3, r * .3))
    t.append('<g transform="rotate(-30 300 400)"><rect x="296" y="140" width="10" height="260" rx="5" fill="#1b1f27"/>'
             '<rect x="288" y="150" width="14" height="230" rx="5" fill="#2b2f38"/><rect x="290" y="150" width="4" height="230" fill="%s"/></g>' % TURUNCU)
    t.append('<path d="M0 400 H600 V444 Q600 480 564 480 H36 Q0 480 0 444 Z" fill="#05070f"/>')
    t.append('<circle cx="300" cy="400" r="14" fill="#3a4150"/>')
    return g.svg(''.join(t))


def motosiklet():
    """Sahil yolunda scooter, küçük akü rozeti"""
    g = _G()
    t = [_arka(g, '#ffcf6b', '#ff7a59')]
    t.append(_gunes(g, 120, 110, 44))
    t.append(_deniz(g, 300, '#2bb3c0', '#0f6b7a'))
    t.append('<path d="M0 372 H600 V444 Q600 480 564 480 H36 Q0 480 0 444 Z" fill="#3a3f4b"/>')
    t.append('<path d="M40 420 H560" stroke="#fff" stroke-width="5" stroke-dasharray="36 26" opacity=".6"/>')
    gv = g.lin('mt', [(0, '#2f6fe4'), (1, '#1d3fa0')])
    t.append('<g transform="translate(170 226)">'
             '<circle cx="40" cy="140" r="44" fill="#1b1f27"/><circle cx="40" cy="140" r="20" fill="#cfd6df"/>'
             '<circle cx="250" cy="140" r="44" fill="#1b1f27"/><circle cx="250" cy="140" r="20" fill="#cfd6df"/>'
             '<path d="M10 110 Q20 70 80 70 L150 70 Q170 100 200 104 L230 40 L250 40 L262 110 Q262 128 240 128 L70 128 Q20 128 10 110 Z" fill="%s"/>'
             '<path d="M60 70 Q70 44 120 46 L150 70 Z" fill="#12203a"/>'
             '<path d="M232 40 L222 0 L262 -6" stroke="#2b2b2b" stroke-width="9" stroke-linecap="round" fill="none"/>'
             '<rect x="252" y="44" width="22" height="14" rx="5" fill="#fff6c8"/>'
             '<rect x="0" y="94" width="16" height="12" rx="4" fill="#ff4d4d"/></g>' % gv)
    t.append('<g transform="translate(440 60)"><rect x="0" y="10" width="110" height="80" rx="12" fill="#262b36"/>'
             '<rect x="14" y="0" width="22" height="14" rx="3" fill="%s"/><rect x="74" y="0" width="22" height="14" rx="3" fill="%s"/>'
             '<rect x="10" y="38" width="90" height="28" rx="6" fill="%s"/>'
             '<text x="55" y="60" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="24" fill="#fff">12V</text></g>' % (ARTI, EKSI, TURUNCU))
    return g.svg(''.join(t))


def aku_ic():
    """Akünün kesiti: 6 hücre, plakalar"""
    g = _G()
    t = [_arka(g, '#20184a', '#0d0a24')]
    kas = g.lin('ks', [(0, '#3a4150'), (1, '#1a1e27')])
    el = g.lin('el', [(0, '#5ec8ff', .55), (1, '#2f6fe4', .55)])
    t.append('<rect x="50" y="110" width="500" height="290" rx="20" fill="%s"/>' % kas)
    t.append('<rect x="50" y="110" width="500" height="40" rx="20" fill="#4b5364"/>')
    t.append('<rect x="100" y="74" width="46" height="40" rx="6" fill="%s"/><rect x="454" y="74" width="46" height="40" rx="6" fill="%s"/>' % (ARTI, EKSI))
    cw = 470 / 6
    for i in range(6):
        x0 = 65 + i * cw
        t.append('<rect x="%.1f" y="160" width="%.1f" height="226" rx="8" fill="%s"/>' % (x0 + 3, cw - 6, el))
        for k in range(6):
            c = '#9aa3b0' if k % 2 == 0 else '#5a3a2a'
            t.append('<rect x="%.1f" y="176" width="6" height="190" rx="2" fill="%s"/>' % (x0 + 12 + k * (cw - 24) / 5.5, c))
        t.append('<text x="%.1f" y="152" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="22" fill="#ffd23f">2,1V</text>' % (x0 + cw / 2))
    t.append('<path d="M60 430 H540" stroke="#ffd23f" stroke-width="4"/><path d="M60 420 v20 M540 420 v20" stroke="#ffd23f" stroke-width="4"/>')
    t.append('<rect x="200" y="410" width="200" height="44" rx="12" fill="#ffd23f"/>'
             '<text x="300" y="442" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="32" fill="#12203a">6 × 2,1 = 12,6V</text>')
    return g.svg(''.join(t))


def far_acik():
    """Gece farları açık unutulmuş araç, saat 03:00"""
    g = _G()
    t = [_gece_gok(g)]
    t.append('<path d="M0 380 H600 V444 Q600 480 564 480 H36 Q0 480 0 444 Z" fill="#141a33"/>')
    t.append('<g transform="translate(400 180)"><path d="M0 60 L80 0 L160 60 V200 H0 Z" fill="#2a3566"/>'
             '<rect x="24" y="90" width="40" height="40" rx="4" fill="#111833"/><rect x="96" y="90" width="40" height="40" rx="4" fill="#111833"/>'
             '<rect x="62" y="150" width="36" height="50" rx="4" fill="#111833"/></g>')
    t.append(_araba(g, -20, 196, 1.0, govde=('#ffb020', '#e07a10'), kar=False, far=True))
    t.append('<g transform="translate(60 52)"><rect width="140" height="70" rx="16" fill="#0b1324" stroke="#ff5252" stroke-width="4"/>'
             '<text x="70" y="50" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="44" fill="#ff5252">03:00</text></g>')
    return g.svg(''.join(t))


def gosterge_isik():
    """Gösterge panelinde yanan kırmızı akü ikazı"""
    g = _G()
    t = [_arka(g, '#16161f', '#050508')]
    t.append('<rect x="40" y="90" width="520" height="300" rx="60" fill="#0c0c14" stroke="#2b2b3a" stroke-width="6"/>')
    hl = g.rad('hl', [(0, '#ff3b3b', .7), (1, '#ff3b3b', 0)])
    t.append('<circle cx="300" cy="240" r="140" fill="%s"/>' % hl)
    t.append('<g transform="translate(300 240)"><rect x="-90" y="-50" width="180" height="110" rx="12" fill="none" stroke="#ff3b3b" stroke-width="12"/>'
             '<rect x="-64" y="-72" width="34" height="22" rx="4" fill="#ff3b3b"/><rect x="30" y="-72" width="34" height="22" rx="4" fill="#ff3b3b"/>'
             '<path d="M-58 4 h34 M-41 -13 v34 M26 4 h34" stroke="#ff3b3b" stroke-width="12" stroke-linecap="round"/></g>')
    for x, c in ((110, '#3a3a48'), (490, '#3a3a48')):
        t.append('<circle cx="%d" cy="240" r="34" fill="none" stroke="%s" stroke-width="8"/>' % (x, c))
    t.append('<path d="M100 330 h40 M460 330 h40" stroke="#3a3a48" stroke-width="10" stroke-linecap="round"/>')
    return g.svg(''.join(t))


def yilbasi():
    """Havai fişekler, hediyeli araba, 2027"""
    g = _G()
    t = [_arka(g, '#120b3d', '#3a1670')]
    import math
    for cx, cy, r, c in ((120, 110, 70, '#ffd23f'), (470, 90, 80, '#ff6b9a'), (300, 60, 50, '#5eead4')):
        for a in range(0, 360, 24):
            t.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="5" stroke-linecap="round"/>' % (
                cx + r * .3 * math.cos(math.radians(a)), cy + r * .3 * math.sin(math.radians(a)),
                cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)), c))
            t.append('<circle cx="%.1f" cy="%.1f" r="5" fill="%s"/>' % (cx + (r + 10) * math.cos(math.radians(a)), cy + (r + 10) * math.sin(math.radians(a)), c))
    t.append('<text x="300" y="250" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="110" fill="#fff">2027</text>')
    t.append('<path d="M0 400 Q300 370 600 400 V444 Q600 480 564 480 H36 Q0 480 0 444 Z" fill="#eef4ff"/>')
    t.append(_araba(g, 100, 236, .95, govde=('#e53935', '#a31d1d'), kar=False, far=True))
    t.append('<g transform="translate(260 248)"><rect x="0" y="0" width="80" height="56" rx="6" fill="#ffd23f"/>'
             '<rect x="34" y="0" width="12" height="56" fill="#e53935"/><rect x="0" y="22" width="80" height="12" fill="#e53935"/>'
             '<path d="M40 0 q-24 -30 -30 -6 q10 8 30 6 q20 2 30 -6 q-6 -24 -30 6" fill="#e53935"/></g>')
    for x, y, s in ((60, 300, 1), (540, 290, .9), (420, 330, .7), (40, 200, .7)):
        t.append(_kar_tanesi(x, y, s, .9))
    return g.svg(''.join(t))


def soru_aku():
    """Spot ışığı altında akü ve soru işaretleri"""
    g = _G()
    t = [_arka(g, '#0d1b3e', '#050a1c')]
    sp = g.lin('sp', [(0, '#fff6c8', .55), (1, '#fff6c8', 0)])
    t.append('<path d="M240 0 L360 0 L520 420 L80 420 Z" fill="%s"/>' % sp)
    t.append('<ellipse cx="300" cy="420" rx="230" ry="26" fill="#fff6c8" opacity=".25"/>')
    t.append(_aku(g, 180, 250, 240, 160, seviye=None, etiket='?'))
    for x, y, s, c, r in ((100, 160, 90, '#F2892F', -14), (480, 170, 110, '#ffd23f', 12), (420, 90, 60, '#5eead4', 8), (150, 70, 54, '#ff6b9a', -8)):
        t.append('<text x="%d" y="%d" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="%d" '
                 'fill="%s" transform="rotate(%d %d %d)">?</text>' % (x, y, s, c, r, x, y))
    return g.svg(''.join(t))


def kontrol_listesi():
    """Pano üzerinde işaretli kontrol listesi ve usta"""
    g = _G()
    t = [_arka(g, '#0f6b63', '#083b38')]
    t.append('<g transform="translate(250 50)"><rect width="300" height="380" rx="22" fill="#fff"/>'
             '<rect x="100" y="-16" width="100" height="40" rx="12" fill="#6b7380"/>')
    for i, ok in enumerate((1, 1, 1, 0)):
        y = 70 + i * 78
        t.append('<rect x="30" y="%d" width="44" height="44" rx="10" fill="%s"/>' % (y, '#3ddc84' if ok else '#e6eaf0'))
        if ok:
            t.append('<path d="M40 %d l10 10 l16 -18" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' % (y + 22))
        t.append('<rect x="92" y="%d" width="%d" height="14" rx="7" fill="#cfd6df"/>' % (y + 15, 170 - (i % 2) * 40))
    t.append('</g>')
    t.append(_usta(g, 130, 170, .95))
    return g.svg(''.join(t))


def dukkan():
    """Fethiye Akü dükkân önü: tente, tabela, vitrinde aküler"""
    g = _G()
    t = [_arka(g, '#7fd3f7', '#d6f1ff')]
    t.append(_bulut(60, 60, .8)); t.append(_bulut(420, 40, .6, .85))
    t.append('<path d="M0 410 H600 V444 Q600 480 564 480 H36 Q0 480 0 444 Z" fill="#c9cfd8"/>')
    t.append('<path d="M0 410 H600" stroke="#9aa3b0" stroke-width="4"/>')
    t.append('<rect x="50" y="90" width="500" height="322" rx="10" fill="#f4eee4"/>')
    t.append('<rect x="70" y="104" width="460" height="64" rx="10" fill="%s"/>' % LAC)
    t.append('<text x="300" y="150" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="44" '
             'letter-spacing="3" fill="#fff">FETHİYE <tspan fill="%s">AKÜ</tspan></text>' % TURUNCU)
    for k in range(10):
        c = TURUNCU if k % 2 == 0 else '#ffffff'
        t.append('<path d="M%d 176 h46 l-6 40 q-17 12 -34 0 Z" fill="%s"/>' % (60 + k * 48, c))
    t.append('<rect x="80" y="226" width="290" height="176" rx="8" fill="#bfe6ff" stroke="%s" stroke-width="6"/>' % LAC)
    for r, yy in enumerate((262, 330)):
        t.append('<rect x="88" y="%d" width="274" height="6" fill="#8d97a6"/>' % (yy + 44))
        for k in range(4):
            x = 100 + k * 66
            t.append('<rect x="%d" y="%d" width="52" height="40" rx="5" fill="#262b36"/>'
                     '<rect x="%d" y="%d" width="40" height="12" rx="3" fill="%s"/>'
                     '<rect x="%d" y="%d" width="10" height="7" rx="2" fill="%s"/><rect x="%d" y="%d" width="10" height="7" rx="2" fill="%s"/>'
                     % (x, yy, x + 6, yy + 16, [TURUNCU, '#2f6fe4', '#3ddc84', SARI][(k + r) % 4],
                        x + 6, yy - 6, ARTI, x + 36, yy - 6, EKSI))
    t.append('<path d="M84 230 L150 230 L90 300 Z" fill="#fff" opacity=".35"/>')
    t.append('<rect x="396" y="226" width="118" height="184" rx="8" fill="#5b3b25" stroke="%s" stroke-width="6"/>' % LAC)
    t.append('<rect x="412" y="244" width="86" height="80" rx="6" fill="#bfe6ff"/><circle cx="494" cy="330" r="6" fill="%s"/>' % SARI)
    t.append('<rect x="412" y="270" width="86" height="28" rx="4" fill="#3ddc84"/>'
             '<text x="455" y="292" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="22" fill="#0b3d26">AÇIK</text>')
    t.append('<g transform="translate(540 360)"><rect x="-22" y="10" width="44" height="40" rx="6" fill="#c2410c"/>'
             '<circle cx="0" cy="-6" r="26" fill="#1f7a5a"/><circle cx="-16" cy="6" r="16" fill="#2c9b6f"/><circle cx="16" cy="6" r="16" fill="#2c9b6f"/></g>')
    return g.svg(''.join(t))


SAHNE = {
    'kis_gece': kis_gece,
    'aku_soguk': aku_soguk,
    'motor_zorlaniyor': motor_zorlaniyor,
    'yaz_sicak': yaz_sicak,
    'usta_aku': usta_aku,
    'takviye': takviye_v2,
    'multimetre': multimetre_v2,
    'tekne_marin': tekne_marin,
    'karavan': karavan,
    'uzun_park': uzun_park,
    'kisa_yol': kisa_yol,
    'start_stop': start_stop,
    'korozyon': korozyon,
    'sarj_cihazi': sarj_cihazi,
    'yagmur_silecek': yagmur_silecek,
    'motosiklet': motosiklet,
    'aku_ic': aku_ic,
    'far_acik': far_acik,
    'gosterge_isik': gosterge_isik,
    'yilbasi': yilbasi,
    'soru_aku': soru_aku,
    'kontrol_listesi': kontrol_listesi,
    'dukkan': dukkan,
    # eski adlar -> yeni sahneler
    'kis_aku': kis_gece,
    'usta': usta_aku,
}
