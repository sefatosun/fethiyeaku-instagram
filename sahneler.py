# -*- coding: utf-8 -*-
"""
Fethiye Akü illüstrasyon kütüphanesi.
Her sahne marka paletinde çizilmiş bir SVG'dir (lacivert zemin üstüne beyaz çizgi, turuncu vurgu).
Kullanım: konular.json içinde "post": {"sahne": "kis_aku", ...}
Yeni sahne eklerken: viewBox 600x480, çizgi kalınlığı 6-8, renkler sadece aşağıdaki sabitler.
"""
W = '#ffffff'
O = '#F2892F'
N1 = '#1a2b4d'   # dolgu lacivert
N2 = '#0e1a30'   # koyu dolgu
DIM = 'rgba(255,255,255,0.35)'


def _flake(x, y, s=1.0, op=0.6):
    r = 9 * s
    return ('<g stroke="#fff" stroke-width="%.1f" stroke-linecap="round" opacity="%.2f">'
            '<path d="M%.1f %.1fv%.1f M%.1f %.1fh%.1f M%.1f %.1fl%.1f %.1f M%.1f %.1fl%.1f %.1f"/></g>'
            % (2.6 * s, op, x, y - r, 2 * r, x - r, y, 2 * r,
               x - r * .7, y - r * .7, 1.4 * r, 1.4 * r, x + r * .7, y - r * .7, -1.4 * r, 1.4 * r))


def _battery(x, y, w=150, h=110, level=3, label=None, plus_left=False):
    """Akü: üstte iki kutup, önde 3 seviyeli gösterge."""
    pl, mi = (x + w * .2, x + w * .68) if plus_left else (x + w * .68, x + w * .2)
    bars = ''
    bw = (w - 60) / 3
    for i in range(3):
        c = O if i < level else 'rgba(255,255,255,0.14)'
        bars += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="4" fill="%s"/>' % (
            x + 22 + i * (bw + 8), y + h * .42, bw, h * .32, c)
    s = ('<rect x="%.1f" y="%.1f" width="26" height="16" rx="3" fill="%s"/>'
         '<rect x="%.1f" y="%.1f" width="26" height="16" rx="3" fill="%s"/>'
         '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="12" fill="%s" stroke="%s" stroke-width="6"/>'
         '<rect x="%.1f" y="%.1f" width="%.1f" height="10" rx="3" fill="%s" opacity="0.9"/>%s'
         % (pl - 13, y - 14, O, mi - 13, y - 14, W,
            x, y, w, h, N2, W, x + 14, y + 14, w - 28, N1, bars))
    s += ('<text x="%.1f" y="%.1f" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" '
          'font-size="22" fill="%s">+</text><text x="%.1f" y="%.1f" text-anchor="middle" '
          'font-family="Barlow Condensed" font-weight="800" font-size="26" fill="%s">−</text>'
          % (pl, y - 20, O, mi, y - 20, W))
    if label:
        s += ('<text x="%.1f" y="%.1f" text-anchor="middle" font-family="Barlow Condensed" font-weight="700" '
              'font-size="30" letter-spacing="3" fill="%s">%s</text>' % (x + w / 2, y + h + 44, W, label))
    return s


def _car(dx=0, dy=0, sc=1.0, frost=False):
    g = ('<g transform="translate(%s %s) scale(%s)">' % (dx, dy, sc) +
         '<path d="M30 262 L30 214 Q30 198 48 196 L120 192 L168 142 Q178 132 194 132 L272 132 Q286 132 292 142 '
         'L322 192 L388 198 Q404 202 404 220 L404 262 Z" fill="%s" stroke="%s" stroke-width="7" stroke-linejoin="round"/>'
         % (N1, W) +
         '<path d="M184 144 L246 144 L246 188 L148 188 Z" fill="rgba(255,255,255,0.16)"/>'
         '<path d="M258 144 L272 144 Q281 144 285 151 L306 188 L258 188 Z" fill="rgba(255,255,255,0.16)"/>'
         '<line x1="252" y1="140" x2="252" y2="192" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
         '<rect x="380" y="218" width="22" height="12" rx="3" fill="%s"/>' % O +
         '<circle cx="104" cy="262" r="44" fill="%s" stroke="#fff" stroke-width="7"/>' % N2 +
         '<circle cx="104" cy="262" r="17" fill="none" stroke="#fff" stroke-width="5" stroke-opacity="0.55"/>'
         '<circle cx="330" cy="262" r="44" fill="%s" stroke="#fff" stroke-width="7"/>' % N2 +
         '<circle cx="330" cy="262" r="17" fill="none" stroke="#fff" stroke-width="5" stroke-opacity="0.55"/>')
    if frost:
        g += ('<g stroke="#fff" stroke-width="2.5" stroke-linecap="round" opacity="0.75">'
              '<path d="M196 150l10 10M212 148l-6 14M226 152l8 8M160 176l12 -6M176 170l6 10M268 152l8 10M272 170l12 -4"/>'
              '</g><path d="M40 194 Q120 186 200 190" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity="0.5"/>')
    return g + '</g>'


# ------------------------------------------------------------------ sahneler
def kis_aku():
    s = ['<svg viewBox="0 0 600 480" fill="none" xmlns="http://www.w3.org/2000/svg">']
    s.append('<circle cx="500" cy="70" r="38" fill="#fff" opacity="0.9"/><circle cx="516" cy="58" r="34" fill="%s"/>' % N1)
    for x, y, k in ((80, 60, 1), (180, 110, .7), (300, 50, .9), (420, 140, .6), (560, 190, .8),
                    (40, 200, .6), (250, 170, .5), (130, 30, .5), (380, 40, .6)):
        s.append(_flake(x, y, k, .55))
    s.append('<ellipse cx="300" cy="438" rx="260" ry="18" fill="#000" opacity="0.35"/>')
    s.append('<path d="M20 432 H580" stroke="#fff" stroke-opacity="0.2" stroke-width="4" stroke-linecap="round"/>')
    s.append(_car(150, 150, 1.0, frost=True))
    # termometre
    s.append('<g><rect x="48" y="210" width="44" height="170" rx="22" fill="%s" stroke="#fff" stroke-width="6"/>'
             '<circle cx="70" cy="398" r="34" fill="%s" stroke="#fff" stroke-width="6"/>'
             '<rect x="62" y="330" width="16" height="64" rx="8" fill="%s"/><circle cx="70" cy="398" r="22" fill="%s"/>'
             '<g stroke="#fff" stroke-width="4" stroke-linecap="round" opacity="0.6">'
             '<path d="M98 240h16M98 270h10M98 300h16M98 330h10"/></g></g>' % (N2, N2, O, O))
    s.append('<text x="70" y="186" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" '
             'font-size="40" fill="#fff">−3°</text>')
    # zayif aku balonu
    s.append('<g transform="translate(392 72)"><rect x="0" y="0" width="150" height="96" rx="18" fill="%s" stroke="#fff" stroke-width="5"/>'
             '<path d="M30 96 L18 126 L58 96" fill="%s" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>'
             '<rect x="22" y="30" width="96" height="44" rx="7" fill="none" stroke="#fff" stroke-width="5"/>'
             '<rect x="118" y="42" width="10" height="20" rx="2" fill="#fff"/>'
             '<rect x="30" y="38" width="24" height="28" rx="4" fill="%s"/></g>' % (N2, N2, O))
    s.append('</svg>')
    return ''.join(s)


def multimetre():
    s = ['<svg viewBox="0 0 600 480" fill="none" xmlns="http://www.w3.org/2000/svg">']
    s.append('<ellipse cx="300" cy="446" rx="250" ry="16" fill="#000" opacity="0.35"/>')
    s.append(_battery(300, 250, 250, 180, level=3))
    # cihaz
    s.append('<g transform="translate(40 60)"><rect x="0" y="0" width="200" height="330" rx="26" fill="%s" stroke="#fff" stroke-width="7"/>'
             '<rect x="22" y="24" width="156" height="92" rx="10" fill="%s" stroke="%s" stroke-width="4"/>'
             '<text x="100" y="94" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" font-size="60" fill="#fff">12,6</text>'
             '<text x="166" y="108" text-anchor="end" font-family="Barlow Condensed" font-weight="700" font-size="20" fill="%s">V</text>'
             '<circle cx="100" cy="196" r="56" fill="%s" stroke="#fff" stroke-width="6"/>'
             '<path d="M100 196 L134 158" stroke="%s" stroke-width="10" stroke-linecap="round"/>'
             '<circle cx="100" cy="196" r="12" fill="#fff"/>'
             '<circle cx="62" cy="292" r="14" fill="%s" stroke="#fff" stroke-width="4"/>'
             '<circle cx="138" cy="292" r="14" fill="%s" stroke="#fff" stroke-width="4"/></g>'
             % (N1, N2, O, O, N2, O, N2, O))
    # problar
    s.append('<path d="M178 352 C230 420, 300 160, 352 236" stroke="#fff" stroke-width="9" stroke-linecap="round"/>'
             '<path d="M102 352 C150 470, 520 140, 487 236" stroke="%s" stroke-width="9" stroke-linecap="round"/>' % O)
    s.append('<rect x="342" y="214" width="20" height="30" rx="5" fill="#fff"/>'
             '<rect x="477" y="214" width="20" height="30" rx="5" fill="%s"/>' % O)
    s.append('</svg>')
    return ''.join(s)


def takviye():
    s = ['<svg viewBox="0 0 600 480" fill="none" xmlns="http://www.w3.org/2000/svg">']
    s.append('<ellipse cx="300" cy="420" rx="270" ry="16" fill="#000" opacity="0.35"/>')
    s.append(_battery(40, 200, 200, 150, level=0, label='BOŞ', plus_left=True))
    s.append(_battery(360, 200, 200, 150, level=3, label='DOLU', plus_left=True))
    # kirmizi kablo: bos + -> dolu +
    s.append('<path d="M80 186 C120 60, 360 60, 400 186" stroke="%s" stroke-width="12" stroke-linecap="round"/>' % O)
    # siyah kablo: dolu - -> sasi
    s.append('<path d="M496 186 C520 110, 380 120, 300 160 S 220 310, 262 330" stroke="#fff" stroke-width="12" '
             'stroke-linecap="round" stroke-dasharray="0"/>')
    s.append('<g transform="translate(262 330)"><path d="M0 0 v22 M-22 22 h44 M-14 32 h28 M-6 42 h12" '
             'stroke="#fff" stroke-width="5" stroke-linecap="round"/></g>')
    s.append('<text x="262" y="402" text-anchor="middle" font-family="Barlow Condensed" font-weight="700" '
             'font-size="22" letter-spacing="3" fill="#fff" opacity="0.8">ŞASİ</text>')
    for n, (x, y) in enumerate(((80, 176), (400, 176), (496, 176), (262, 322)), 1):
        s.append('<circle cx="%d" cy="%d" r="24" fill="%s" stroke="%s" stroke-width="4"/>'
                 '<text x="%d" y="%d" text-anchor="middle" font-family="Barlow Condensed" font-weight="800" '
                 'font-size="30" fill="%s">%d</text>' % (x, y - 34, O, N2, x, y - 24, N2, n))
    s.append('</svg>')
    return ''.join(s)


SAHNE = {
    'kis_aku': kis_aku,
    'multimetre': multimetre,
    'takviye': takviye,
}
