# -*- coding: utf-8 -*-
"""
Fethiye Akü — format motoru (v2).

Her gün farklı görünüşte bir format. Hepsi aynı marka DNA'sını taşır
(Barlow fontları, turuncu #F2892F, Fethiye Akü logosu) ama zemin, yerleşim ve
anlatım dili farklıdır.

  mit      Pzt  kaydırmalı çoklu görsel, krem zemin, "Mit mi gerçek mi?"
  cizim    Sal  lacivert kart + illüstrasyon (brandkit + sahneler)
  reels    Çar  15 sn hareketli video (1080x1920 MP4)
  vitrin   Per  turuncu zemin, büyük ürün, dergi kapağı
  tahmin   Cum  açık zemin, A/B sorusu, cevap ertesi gün yorumda
  rakam    Cmt  koyu zemin, dev turuncu rakam
  hizmet   Paz  turuncu/lacivert ikiye bölünmüş, usta illüstrasyonu

uret(gun_dict, cikti_klasoru, slug) -> {'feed': [jpg...], 'story': jpg | None,
                                        'video': mp4 | None, 'cover': jpg | None}
"""
import base64, io, json, pathlib, subprocess, sys, tempfile

KIT = pathlib.Path(__file__).resolve().parent
A = KIT / 'assets'
sys.path.insert(0, str(KIT))

NAVY = '#12203a'
NAVY_D = '#0b1324'
OR = '#F2892F'
KREM = '#F4EEE4'
ACIK = '#EEF1F6'
TEL = '0850 259 00 48'


# ---------------------------------------------------------------- yardımcılar
def _b64(b):
    return base64.b64encode(b).decode()


def asset(name):
    p = A / name
    mime = 'image/jpeg' if p.suffix.lower() in ('.jpg', '.jpeg') else 'image/png'
    return 'data:%s;base64,%s' % (mime, _b64(p.read_bytes()))


def asset_koyu(name, renk=(18, 32, 58)):
    """Logodaki beyaz/açık pikselleri laciverte çevirir (açık zemin için)."""
    from PIL import Image
    import numpy as np
    im = Image.open(A / name).convert('RGBA')
    a = np.asarray(im).astype(np.float32)
    rgb = a[..., :3]
    mn = rgb.min(-1); sat = rgb.max(-1) - mn
    t = (np.clip((mn - 150) / 80.0, 0, 1) * np.clip((60 - sat) / 40.0, 0, 1))[..., None]
    rgb2 = rgb * (1 - t) + np.array(renk, dtype=np.float32) * t
    out = Image.fromarray(np.dstack([rgb2, a[..., 3]]).astype('uint8'), 'RGBA')
    buf = io.BytesIO(); out.save(buf, 'PNG')
    return 'data:image/png;base64,' + _b64(buf.getvalue())


def asset_kirp(name):
    """Ürün görselinin şeffaf kenarlarını kırpar (ürün kadrajı dolsun)."""
    from PIL import Image
    im = Image.open(A / name).convert('RGBA')
    bb = im.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox()
    if bb:
        im = im.crop(bb)
    buf = io.BytesIO(); im.save(buf, 'PNG')
    return 'data:image/png;base64,' + _b64(buf.getvalue())


def oran(name):
    from PIL import Image
    im = Image.open(A / name)
    return im.width / im.height


def font_css():
    return (KIT / 'fontcss.txt').read_text(encoding='utf-8')


def tel_svg(s, renk=OR):
    return ('<svg width="%d" height="%d" viewBox="0 0 24 24" fill="%s"><path d="M6.6 10.8c1.1 2.2 2.9 4 5.1 5.1l1.7-1.7'
            'c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.5.6.6 0 1 .4 1 1V19c0 .6-.4 1-1 1C9.9 20 4 14.1 4 6.9c0-.6.4-1 1-1h3.4c.6 0 1 '
            '.4 1 1 0 1.2.2 2.4.6 3.5.1.3 0 .7-.2 1l-1.7 1.7z"/></svg>' % (s, s, renk))


def o(s):
    """<o>..</o> -> turuncu vurgu"""
    return (s or '').replace('<o>', '<span class="or">').replace('</o>', '</span>')


BASE = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{background:#000}
.c{position:relative;overflow:hidden;font-family:Barlow,Helvetica,sans-serif;display:flex;flex-direction:column}
.cond{font-family:'Barlow Condensed',sans-serif}
.or{color:#F2892F}
.up{text-transform:uppercase}
"""


def sayfa(W, H, govde, css='', bg=NAVY):
    return ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><style>%s%s%s</style></head>'
            '<body><div class="c" style="width:%dpx;height:%dpx;background:%s">%s</div></body></html>'
            % (font_css(), BASE, css, W, H, bg, govde))


def imza(koyu=False, h=96, tel=True, renk_tel=None):
    """Alt imza: logo + telefon (yan yana, sade)."""
    logo = asset_koyu('logo-fethiyeaku.png') if koyu else asset('logo-fethiyeaku.png')
    tc = NAVY if koyu else '#ffffff'
    t = ''
    if tel:
        t = ('<div style="display:flex;align-items:center;gap:12px;font-weight:600;letter-spacing:2px;'
             'font-size:%dpx;color:%s">%s<span>%s</span></div>' % (int(h * .36), tc,
                                                                     tel_svg(int(h * .36), renk_tel or OR), TEL))
    return ('<div style="display:flex;align-items:center;justify-content:space-between;width:100%%">'
            '<img src="%s" style="height:%dpx;display:block">%s</div>' % (logo, h, t))


# ================================================================ MİT
def mit_slaytlar(d, W, H):
    """d: iddia, hukum ('MİT'|'GERÇEK'), aciklama_baslik, aciklama, detaylar[[b,m]...], son"""
    css = """
.pill{display:inline-block;background:#F2892F;color:#fff;font-weight:700;letter-spacing:4px;border-radius:999px}
.q{font-family:'Barlow Condensed',sans-serif;font-weight:800;color:#12203a;line-height:.98;text-transform:uppercase}
.p{color:#12203a;font-weight:500;line-height:1.38}
.mut{color:rgba(18,32,58,.55);font-weight:600;letter-spacing:3px}
.stamp{display:inline-flex;align-items:center;gap:18px;border:10px solid;border-radius:26px;
  font-family:'Barlow Condensed',sans-serif;font-weight:800;letter-spacing:4px;transform:rotate(-6deg)}
"""
    pad = 92
    n = 2 + len(d.get('detaylar', [])) + 1
    tall = H > 1500
    out = []

    def cerceve(i, ic):
        return sayfa(W, H, (
            '<div style="padding:%dpx %dpx %dpx;flex:1;display:flex;flex-direction:column">'
            '<div style="display:flex;justify-content:space-between;align-items:center">'
            '<span class="pill" style="font-size:24px;padding:12px 26px">MİT Mİ, GERÇEK Mİ?</span>'
            '<span class="mut" style="font-size:26px">%d / %d</span></div>%s'
            '<div style="margin-top:auto">%s</div></div>'
            % (pad + (60 if tall else 0), pad, pad - 20, i, n, ic, imza(koyu=True, h=74))), css, KREM)

    # 1 kapak
    out.append(cerceve(1, (
        '<div style="flex:1;display:flex;flex-direction:column;justify-content:center">'
        '<div class="cond" style="font-size:260px;line-height:.6;color:#F2892F;font-weight:800;height:120px">“</div>'
        '<div class="q" style="font-size:%dpx;margin-top:10px">%s</div>'
        '<div class="mut" style="font-size:30px;margin-top:46px;display:flex;align-items:center;gap:14px">'
        'CEVAP İÇİN KAYDIR <span style="font-size:44px;color:#F2892F">→</span></div></div>'
        % (118 if len(d['iddia']) < 40 else 96, o(d['iddia'])))))
    # 2 hüküm
    mit = d['hukum'].upper().startswith('M')
    renk = OR if mit else NAVY
    isaret = '✕' if mit else '✓'
    out.append(cerceve(2, (
        '<div style="flex:1;display:flex;flex-direction:column;justify-content:center">'
        '<div><span class="stamp" style="font-size:150px;padding:6px 44px;color:%s;border-color:%s">%s %s</span></div>'
        '<div class="q" style="font-size:66px;margin-top:70px">%s</div>'
        '<div class="p" style="font-size:38px;margin-top:26px">%s</div></div>'
        % (renk, renk, isaret, d['hukum'].upper(), o(d['aciklama_baslik']), o(d['aciklama'])))))
    # detaylar
    for j, (b, m) in enumerate(d.get('detaylar', [])):
        out.append(cerceve(3 + j, (
            '<div style="flex:1;display:flex;flex-direction:column;justify-content:center">'
            '<div class="cond" style="font-size:200px;font-weight:800;color:#F2892F;line-height:.9">%02d</div>'
            '<div class="q" style="font-size:70px;margin-top:20px">%s</div>'
            '<div class="p" style="font-size:38px;margin-top:24px">%s</div></div>' % (j + 1, o(b), o(m)))))
    # son
    out.append(sayfa(W, H, (
        '<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:%dpx;text-align:center">'
        '<div class="cond" style="font-size:40px;color:#F2892F;font-weight:700;letter-spacing:6px">%d / %d</div>'
        '<div class="cond up" style="font-size:96px;font-weight:800;color:#fff;line-height:.98;margin-top:30px">%s</div>'
        '<div style="font-size:36px;color:rgba(255,255,255,.75);margin-top:34px;font-weight:500">🔖 Kaydet &nbsp;·&nbsp; 📤 Bilmeyen birine gönder</div>'
        '<img src="%s" style="height:170px;margin-top:90px">'
        '<div style="display:flex;align-items:center;gap:14px;color:#fff;font-size:44px;font-weight:600;letter-spacing:2px;margin-top:30px">%s<span>%s</span></div>'
        '</div>' % (pad, n, n, o(d.get('son', 'Siz bunu biliyor muydunuz?')),
                    asset('logo-fethiyeaku.png'), tel_svg(44), TEL)), css, NAVY))
    return out


# ================================================================ TAHMİN
def tahmin_slayt(d, W, H):
    """d: soru, a{gorsel|metin,etiket}, b{...}, ipucu"""
    tall = H > 1500
    css = """
.card{flex:1;background:#fff;border-radius:34px;display:flex;flex-direction:column;align-items:center;justify-content:center;
  box-shadow:0 18px 40px rgba(18,32,58,.12);position:relative;padding:30px}
.harf{position:absolute;top:-34px;left:50%;transform:translateX(-50%);width:78px;height:78px;border-radius:50%;
  background:#12203a;color:#fff;font-family:'Barlow Condensed',sans-serif;font-weight:800;font-size:46px;
  display:flex;align-items:center;justify-content:center;border:6px solid #EEF1F6}
"""

    def kart(k, x):
        if x.get('gorsel'):
            ic = '<img src="%s" style="width:100%%;max-height:%dpx;object-fit:contain">' % (asset(x['gorsel']), 300 if not tall else 360)
        else:
            ic = ('<div class="cond" style="font-size:96px;font-weight:800;color:#12203a;line-height:1">%s</div>' % o(x['metin']))
        et = x.get('etiket', '')
        return ('<div class="card"><div class="harf">%s</div>%s'
                '<div style="margin-top:22px;font-size:30px;font-weight:600;color:#12203a;text-align:center">%s</div></div>'
                % (k, ic, et))

    yon = 'column' if tall else 'row'
    return sayfa(W, H, (
        '<div style="padding:%dpx 80px 60px;flex:1;display:flex;flex-direction:column">'
        '<div><span style="display:inline-block;background:#12203a;color:#fff;font-weight:700;letter-spacing:5px;'
        'border-radius:999px;font-size:26px;padding:12px 28px">TAHMİN ET</span></div>'
        '<div class="cond up" style="font-size:%dpx;font-weight:800;color:#12203a;line-height:.98;margin-top:34px">%s</div>'
        '<div style="flex:1;display:flex;flex-direction:%s;gap:%dpx;margin:%dpx 0 40px">%s%s</div>'
        '<div style="background:#F2892F;color:#fff;border-radius:22px;padding:24px 30px;font-size:34px;font-weight:700;'
        'text-align:center">Cevabını yorumlara yaz 👇 &nbsp;Doğru cevap yarın</div>'
        '<div style="margin-top:36px">%s</div></div>'
        % (140 if tall else 80, 84 if len(d['soru']) < 44 else 70, o(d['soru']), yon,
           70 if tall else 40, 70 if tall else 56, kart('A', d['a']), kart('B', d['b']), imza(koyu=True, h=70))),
        css, ACIK)


# ================================================================ RAKAM
def rakam_slayt(d, W, H):
    """d: ust, rakam, etiket, aciklama"""
    tall = H > 1500
    fs = 330 if len(d['rakam']) <= 5 else (250 if len(d['rakam']) <= 7 else 190)
    css = """.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.035) 2px,transparent 2px),
linear-gradient(90deg,rgba(255,255,255,.035) 2px,transparent 2px);background-size:90px 90px}"""
    return sayfa(W, H, (
        '<div class="grid"></div>'
        '<div style="position:relative;flex:1;display:flex;flex-direction:column;padding:%dpx 90px 64px">'
        '<div style="font-weight:700;letter-spacing:6px;font-size:28px;color:rgba(255,255,255,.65)" class="up">%s</div>'
        '<div style="flex:1;display:flex;flex-direction:column;justify-content:center">'
        '<div class="cond" style="font-size:%dpx;font-weight:800;color:#F2892F;line-height:.85;letter-spacing:-4px">%s</div>'
        '<div class="cond up" style="font-size:78px;font-weight:800;color:#fff;line-height:1;margin-top:26px">%s</div>'
        '<div style="width:140px;height:8px;background:#F2892F;margin:40px 0 34px;border-radius:4px"></div>'
        '<div style="font-size:40px;color:rgba(255,255,255,.82);font-weight:500;line-height:1.38;max-width:860px">%s</div></div>'
        '%s</div>' % (150 if tall else 96, o(d['ust']), fs, d['rakam'], o(d['etiket']), o(d['aciklama']),
                      imza(h=84))), css, NAVY_D)


# ================================================================ VİTRİN
def vitrin_slayt(d, W, H):
    """d: marka_logo, urun, ust, ad, alt, chips[]"""
    tall = H > 1500
    r = oran(d['marka_logo'])
    lh = 54
    chips = ''.join('<span style="background:#fff;color:#12203a;border-radius:999px;padding:14px 30px;'
                    'font-family:\'Barlow Condensed\',sans-serif;font-weight:800;font-size:40px;letter-spacing:1px">%s</span>' % c
                    for c in d.get('chips', []))
    return sayfa(W, H, (
        '<div style="position:absolute;right:-180px;top:%dpx;width:760px;height:760px;border-radius:50%%;'
        'background:rgba(255,255,255,.14)"></div>'
        '<div style="position:relative;flex:1;display:flex;flex-direction:column;padding:%dpx 80px 60px">'
        '<div style="display:flex;justify-content:space-between;align-items:center">'
        '<div style="background:#fff;border-radius:18px;padding:18px 28px;display:flex">'
        '<img src="%s" style="height:%dpx;width:%dpx;display:block"></div>'
        '<div style="color:#fff;font-weight:700;letter-spacing:5px;font-size:24px" class="up">%s</div></div>'
        '<div style="flex:1;position:relative;margin:30px 0">'
        '<img src="%s" style="position:absolute;inset:0;width:100%%;height:100%%;object-fit:contain;'
        'filter:drop-shadow(0 40px 50px rgba(90,40,0,.45))"></div>'
        '<div class="cond up" style="font-size:%dpx;font-weight:800;color:#fff;line-height:.92">%s</div>'
        '<div style="font-size:36px;color:#12203a;font-weight:600;margin-top:16px">%s</div>'
        '<div style="display:flex;gap:16px;margin-top:30px;flex-wrap:wrap">%s</div>'
        '<div style="height:3px;background:rgba(255,255,255,.4);margin:44px 0 34px"></div>'
        '%s</div>' % (260 if tall else 120, 130 if tall else 72, asset_koyu(d['marka_logo']), lh, int(lh * r),
                      o(d.get('ust', '')), asset(d['urun']), 130 if len(d['ad']) < 14 else 104, d['ad'],
                      o(d.get('alt', '')), chips, imza(h=80, renk_tel='#fff'))), '', OR)


# ================================================================ ÇİZİM (lacivert kart)
def cizim_slayt(d, W, H):
    import brandkit
    fmt = '9x16' if H > 1500 else '4x5'
    return brandkit.build(brandkit.post_from_dict(d), fmt)


# ================================================================ HİZMET (Pazar)
def hizmet_slayt(d, W, H):
    """d: ust, h1, h2, maddeler[], sahne"""
    from sahneler import SAHNE
    tall = H > 1500
    svg = SAHNE[d.get('sahne', 'usta')]().replace('<svg ', "<svg width='100%' height='100%' preserveAspectRatio='xMidYMid meet' ")
    md = ''.join('<div style="display:flex;align-items:center;gap:16px;font-size:34px;font-weight:600;color:#fff">'
                 '<span style="width:40px;height:40px;border-radius:50%%;background:#F2892F;display:flex;align-items:center;'
                 'justify-content:center;font-size:24px">✓</span>%s</div>' % m for m in d.get('maddeler', []))
    return sayfa(W, H, (
        '<div style="background:#F2892F;padding:%dpx 80px 56px">'
        '<div style="font-weight:700;letter-spacing:6px;font-size:28px;color:#12203a" class="up">%s</div>'
        '<div class="cond up" style="font-size:%dpx;font-weight:800;color:#fff;line-height:.94;margin-top:18px">%s<br>'
        '<span style="color:#12203a">%s</span></div></div>'
        '<div style="flex:1;display:flex;flex-direction:column;padding:50px 80px 60px">'
        '<div style="flex:1;min-height:0;position:relative">'
        '<div style="position:absolute;inset:0">%s</div></div>'
        '<div style="display:flex;flex-direction:column;gap:16px;margin:30px 0 44px">%s</div>%s</div>'
        % (140 if tall else 80, o(d.get('ust', '')), 110 if tall else 96, d['h1'], d['h2'], svg, md,
           imza(h=84))), '', NAVY)


# ================================================================ REELS
TEMALAR = {
    # ad: (zemin üst, zemin alt, vurgu, yazı, logo koyu mu)
    'gece':      ('#0f1b3d', '#26307a', '#F2892F', '#ffffff', False),
    'gunbatimi': ('#3b1d4f', '#c2410c', '#FDE047', '#ffffff', False),
    'turuncu':   ('#F2892F', '#d9541e', '#12203a', '#ffffff', False),
    'nane':      ('#0f6b63', '#083b38', '#FDE047', '#ffffff', False),
    'bordo':     ('#5b1424', '#a31d35', '#ffd23f', '#ffffff', False),
    'mor':       ('#2b1d5c', '#5b21b6', '#F2892F', '#ffffff', False),
    'krem':      ('#F4EEE4', '#e6d9c4', '#e0661b', '#12203a', True),
    'gokyuzu':   ('#0b5cad', '#0a2a5e', '#ffd23f', '#ffffff', False),
}
TEMA_SIRASI = ['gece', 'gunbatimi', 'nane', 'turuncu', 'mor', 'bordo', 'gokyuzu', 'krem']


def _sh(ad):
    """Sahne adı ya da gerçek görsel:
       'foto:site/dosya.jpg'            -> beyaz, gölgeli kart içinde fotoğraf
       'urunler:a.jpg,b.jpg,c.jpg'      -> yan yana ürün kartları (assets/ altına göre yol)"""
    if ad.startswith('foto:'):
        return '<div class="fkart"><img src="%s"></div>' % asset(ad[5:])
    if ad.startswith('urunler:'):
        ks = ad[8:].split(',')
        return '<div class="ukatar">%s</div>' % ''.join(
            '<div class="fkart k%d" style="animation-delay:%.2fs"><img src="%s"></div>' % (i, .12 * i, asset(k)) for i, k in enumerate(ks))
    from sahneler import SAHNE
    return SAHNE[ad]().replace('<svg ', "<svg width='100%' height='100%' ")


ETIKET = {'mit': 'MİT Mİ, GERÇEK Mİ?', 'tahmin': 'TAHMİN ET', 'rakam': 'SAYILARLA AKÜ',
          'vitrin': 'VİTRİN', 'hizmet': 'FETHİYE AKÜ SERVİS'}


def _kapanis(d, t0, koyu):
    ic = ('<div class="cond up k1" style="font-size:calc(var(--f)*104px)">%s</div>'
          '<div class="am" style="margin-top:28px">🔖 Kaydet &nbsp;·&nbsp; 📤 Paylaş</div>'
          '<div class="telk">%s<span>%s</span></div>' % (o(d.get('son', 'Ücretsiz akü testi <o>2 dakika</o>')), tel_svg(54, '#fff'), TEL))
    return dict(m=ic, g=_sh(d.get('son_sahne', 'usta_aku')), t0=t0, t1=15.0)


def _seg_adim(d):
    seg = [dict(m='<div class="cond up k1">%s</div><div class="cond up k2">%s</div>' % (o(d['kanca']), o(d.get('kanca2', ''))),
                g=_sh(d.get('kanca_sahne', 'kis_gece')), t0=0.0, t1=3.0)]
    for i, a in enumerate(d['adimlar'][:3]):
        sh = a[2] if len(a) > 2 else d.get('kanca_sahne', 'kis_gece')
        seg.append(dict(m='<div class="satir"><div class="cond no">%d</div><div class="cond up ab">%s</div></div>'
                          '<div class="am">%s</div>' % (i + 1, o(a[0]), o(a[1])),
                        g=_sh(sh), t0=3.0 + 3 * i, t1=6.0 + 3 * i))
    return seg


def _seg_mit(d):
    mit = d['hukum'].upper().startswith('M')
    renk = '#ff4d4d' if mit else '#3ddc84'
    damga = ('<div class="damga" style="color:%s;border-color:%s">%s %s</div>'
             % (renk, renk, '✕' if mit else '✓', 'MİT' if mit else 'GERÇEK'))
    return [
        dict(m='<div class="cond tirnak">“</div><div class="cond up k1" style="font-size:calc(var(--f)*96px)">%s</div>'
               '<div class="am" style="margin-top:26px">Sence? 🤔</div>' % o(d['iddia']),
             g=_sh(d.get('kanca_sahne', 'soru_aku')), t0=0.0, t1=4.0, gir='asagi'),
        dict(m='%s<div class="cond up ab" style="margin-top:44px">%s</div>' % (damga, o(d['aciklama_baslik'])),
             g=_sh(d.get('hukum_sahne', d.get('kanca_sahne', 'soru_aku'))), t0=4.0, t1=8.0, gir='buyu'),
        dict(m='<div class="cond up ab">%s</div><div class="am">%s</div>' % (o(d.get('detay_baslik', 'Peki neden?')), o(d['aciklama'])),
             g=_sh(d.get('aciklama_sahne', 'usta_aku')), t0=8.0, t1=12.0),
    ]


def _seg_rakam(d):
    sayi = d['sayi']
    ond = int(d.get('ondalik', 0))
    return [
        dict(m='<div class="cond up k1">%s</div><div class="cond up k2">%s</div>' % (o(d['kanca']), o(d.get('kanca2', ''))),
             g=_sh(d.get('kanca_sahne', 'soru_aku')), t0=0.0, t1=3.0, gir='asagi'),
        dict(m='<div class="dev cond"><span>%s</span><span data-sayi="%s" data-ondalik="%d" data-t0="3.3" data-t1="5.6">0</span>'
               '<span class="birim">%s</span></div><div class="cond up ab" style="margin-top:10px">%s</div>'
               % (d.get('on', ''), sayi, ond, d.get('birim', ''), o(d['etiket'])),
             g=_sh(d.get('rakam_sahne', 'aku_ic')), t0=3.0, t1=8.0, gir='buyu'),
        dict(m='<div class="cond up ab">%s</div><div class="am">%s</div>' % (o(d.get('detay_baslik', 'Ne demek?')), o(d['aciklama'])),
             g=_sh(d.get('aciklama_sahne', 'usta_aku')), t0=8.0, t1=12.0),
    ]


def _kart(k, x):
    if x.get('sahne'):
        ic = '<div class="kg">%s</div>' % _sh(x['sahne'])
    elif x.get('gorsel'):
        ic = '<div class="kg"><img src="%s"></div>' % asset(x['gorsel'])
    else:
        ic = ('<div class="kg"><div class="cond up" style="font-size:84px;font-weight:800;color:#12203a;text-align:center;'
              'line-height:.95">%s</div></div>' % o(x['metin']))
    return '<div class="kart"><div class="harf cond">%s</div>%s<div class="ket">%s</div></div>' % (k, ic, x.get('etiket', ''))


def _seg_tahmin(d):
    ab = '<div class="ab2">%s%s</div><div class="geri cond"><span>3</span><span>2</span><span>1</span></div>' % (
        _kart('A', d['a']), _kart('B', d['b']))
    return [
        dict(m='<div class="cond up k1" style="font-size:calc(var(--f)*100px)">%s</div>' % o(d['soru']),
             g=_sh(d.get('kanca_sahne', 'soru_aku')), t0=0.0, t1=3.5, gir='asagi'),
        dict(m='<div class="cond up ab">%s</div><div class="am">%s</div>' % (o(d.get('soru_kisa', d['soru'])), o(d.get('ipucu', 'A mı, B mi? Süren başladı!'))),
             g=ab, t0=3.5, t1=11.0, gir='buyu', ham=True),
    ]


def _seg_vitrin(d):
    r = oran(d['marka_logo'])
    chips = ''.join('<span class="chip cond" style="animation:pop .45s %.2fs both cubic-bezier(.2,.9,.3,1.3)">%s</span>'
                    % (4.2 + .45 * i, c) for i, c in enumerate(d.get('chips', [])))
    if d['urun'].lower().endswith(('.jpg', '.jpeg')):  # beyaz zeminli ürün fotoğrafı -> kart
        ui = '<div class="ukart"><img src="%s"></div>' % asset(d['urun'])
    else:
        ui = '<img class="ui" src="%s">' % asset_kirp(d['urun'])
    urun = ('<div class="urun">%s<div class="mlogo"><img src="%s" style="height:60px;width:%dpx"></div></div>'
            % (ui, asset_koyu(d['marka_logo']), int(60 * r)))
    return [
        dict(m='<div class="cond up k1">%s</div><div class="cond up k2">%s</div>' % (o(d['kanca']), o(d.get('kanca2', ''))),
             g=_sh(d.get('kanca_sahne', 'soru_aku')), t0=0.0, t1=3.0),
        dict(m='<div class="ust up">%s</div><div class="cond up k1" style="font-size:calc(var(--f)*112px)">%s</div>'
               '<div class="am" style="margin-top:14px">%s</div><div class="chips">%s</div>'
               % (o(d.get('ust', '')), d['ad'], o(d.get('alt', '')), chips),
             g=urun, t0=3.0, t1=9.0, gir='buyu', ham=True),
        dict(m='<div class="cond up ab">%s</div><div class="am">%s</div>' % (o(d.get('neden_baslik', 'Kimin için?')), o(d['neden'])),
             g=_sh(d.get('neden_sahne', 'usta_aku')), t0=9.0, t1=12.0),
    ]


def _seg_hizmet(d):
    md = ''.join('<div class="md" style="animation:gir .4s %.2fs both"><span class="tik" style="animation:tik .35s %.2fs both">✓</span>%s</div>'
                 % (3.6 + 1.6 * i, 4.0 + 1.6 * i, o(m)) for i, m in enumerate(d['maddeler'][:5]))
    return [
        dict(m='<div class="cond up k1">%s</div><div class="cond up k2">%s</div>' % (o(d['kanca']), o(d.get('kanca2', ''))),
             g=_sh(d.get('kanca_sahne', 'usta_aku')), t0=0.0, t1=3.0, gir='asagi'),
        dict(m='<div class="cond up ab" style="margin-bottom:20px">%s</div>%s' % (o(d['baslik']), md),
             g=_sh(d.get('liste_sahne', 'kontrol_listesi')), t0=3.0, t1=12.0),
    ]


SEG = {'reels': _seg_adim, 'mit': _seg_mit, 'rakam': _seg_rakam, 'tahmin': _seg_tahmin,
       'vitrin': _seg_vitrin, 'hizmet': _seg_hizmet}

# Her formatta kontrol edilecek anlar (ms) — kılavuz bu kareleri açıp bakar.
KONTROL = {'reels': [1500, 4700, 7700, 10700, 13900], 'mit': [2000, 6000, 10000, 13900],
           'rakam': [1500, 6500, 10000, 13900], 'tahmin': [2000, 6000, 9300, 13900],
           'vitrin': [1500, 6500, 10500, 13900], 'hizmet': [1500, 11000, 13900]}

_JS = r"""
function fit(){document.body.classList.add('olc');document.querySelectorAll('.mk').forEach(function(m){var f=1;m.style.setProperty('--f',f);
 while((m.scrollHeight>540||m.scrollWidth>m.clientWidth+2)&&f>.42){f-=.03;m.style.setProperty('--f',f)}});
 document.body.classList.remove('olc');}
window.zaman=function(t){document.querySelectorAll('[data-sayi]').forEach(function(e){
 var a=+e.dataset.t0*1000,b=+e.dataset.t1*1000,v=+e.dataset.sayi,dc=+(e.dataset.ondalik||0);
 var p=Math.min(1,Math.max(0,(t-a)/(b-a)));p=1-Math.pow(1-p,3);
 e.textContent=(v*p).toLocaleString('tr-TR',{minimumFractionDigits:dc,maximumFractionDigits:dc});});};
document.fonts.ready.then(function(){fit();window.zaman(0);window.__hazir=true;});
"""


def reels_html(d, fmt='reels', sure=15.0):
    """Tüm video formatları için ortak 15 sn'lik çerçeve.
    fmt: reels | mit | rakam | tahmin | vitrin | hizmet  (alanlar: takvim.json ve KILAVUZ.md)"""
    W, H = 1080, 1920
    z1, z2, ac, yz, koyu = TEMALAR[d.get('tema', 'gece')]
    logo = asset_koyu('logo-fethiyeaku.png') if koyu else asset('logo-fethiyeaku.png')
    alt = 'rgba(18,32,58,.78)' if koyu else 'rgba(255,255,255,.86)'
    seg = SEG[fmt](d)
    seg.append(_kapanis(d, seg[-1]['t1'], koyu))
    if fmt == 'tahmin':
        seg[-1]['m'] = ('<div class="cond up k1" style="font-size:calc(var(--f)*100px)">Cevabını <o>yorumlara</o> yaz 👇</div>'
                        '<div class="am" style="margin-top:24px">Doğru cevap yarın burada. Kaydet, kaçırma!</div>'
                        '<div class="telk">%s<span>%s</span></div>' % (tel_svg(54, '#fff'), TEL)).replace('<o>', '<span class="or">').replace('</o>', '</span>')
    GIR = {'sag': 'gir', 'asagi': 'dus', 'buyu': 'buyu'}
    parca = ''
    for i, s in enumerate(seg):
        son = i == len(seg) - 1
        t0, t1 = s['t0'], s['t1']
        anim_m = '%s .55s %.2fs both cubic-bezier(.2,.9,.3,1.15)' % (GIR[s.get('gir', 'sag')], t0 + (0 if i == 0 else .05))
        anim_s = 'pop .7s %.2fs both cubic-bezier(.2,.9,.3,1.2)' % (t0 + .15)
        if not s.get('ham'):
            anim_s += ', yuz 2.4s %.2fs ease-in-out infinite' % (t0 + .85)
        if not son:
            anim_m += ', cik .35s %.2fs forwards' % (t1 - .35)
            anim_s += ', cik2 .35s %.2fs forwards' % (t1 - .35)
        g = s['g'] if s.get('ham') else '<div class="sh">%s</div>' % s['g']
        parca += ('<div class="seg"><div class="mk" style="animation:%s">%s</div>'
                  '<div class="sk" style="animation:%s">%s</div></div>' % (anim_m, s['m'], anim_s, g))
    et = d.get('rozet') or ETIKET.get(fmt)
    etk = '<div class="etk">%s</div>' % et if et else ''
    css = """
:root{--ac:%(ac)s;--yz:%(yz)s}
.or{color:var(--ac)}
@keyframes cizgi{from{transform:translateY(0)}to{transform:translateY(240px)}}
@keyframes gir{from{transform:translateX(105%%);opacity:0}to{transform:translateX(0);opacity:1}}
@keyframes dus{from{transform:translateY(-120px);opacity:0}to{transform:translateY(0);opacity:1}}
@keyframes buyu{from{transform:scale(.6);opacity:0}to{transform:scale(1);opacity:1}}
@keyframes cik{to{transform:translateX(-105%%);opacity:0}}
@keyframes pop{from{transform:scale(.82) translateY(60px);opacity:0}to{transform:scale(1) translateY(0);opacity:1}}
@keyframes cik2{to{transform:scale(.9) translateY(40px);opacity:0}}
@keyframes yuz{0%%,100%%{translate:0 0}50%%{translate:0 -16px}}
@keyframes bar{from{width:0}to{width:100%%}}
@keyframes nabiz{0%%,100%%{transform:scale(1)}50%%{transform:scale(1.05)}}
@keyframes damga{0%%{transform:scale(3) rotate(-14deg);opacity:0}60%%{transform:scale(.92) rotate(-6deg);opacity:1}100%%{transform:scale(1) rotate(-6deg);opacity:1}}
@keyframes tik{from{transform:scale(0)}to{transform:scale(1)}}
@keyframes say{0%%{transform:scale(2.2);opacity:0}25%%{transform:scale(1);opacity:1}80%%{opacity:1}100%%{transform:scale(.7);opacity:0}}
@keyframes kay{0%%{transform:translate(0,0)}100%%{transform:translate(60px,-80px)}}
.olc *{animation:none!important}
.bg{position:absolute;inset:0;background:linear-gradient(170deg,%(z1)s,%(z2)s)}
.st{position:absolute;inset:-300px;opacity:.06;background:repeating-linear-gradient(135deg,%(yz)s 0 4px,transparent 4px 120px);
  animation:cizgi %(sure)ss linear both}
.blob{position:absolute;border-radius:50%%;filter:blur(70px);animation:kay %(sure)ss linear both}
.ilerleme{position:absolute;left:0;top:0;height:12px;background:var(--ac);animation:bar %(sure)ss linear both;z-index:5}
.logo{position:absolute;left:90px;top:96px;height:110px;z-index:5}
.etk{position:absolute;right:90px;top:124px;z-index:5;background:var(--ac);color:%(etr)s;font-weight:700;letter-spacing:4px;
  font-size:26px;padding:14px 26px;border-radius:999px}
.seg{position:absolute;inset:0}
.mk{position:absolute;left:90px;right:120px;top:290px;--f:1}
.sk{position:absolute;left:70px;right:70px;top:860px;height:760px}
.sh{width:100%%;height:100%%;filter:drop-shadow(0 30px 40px rgba(0,0,0,.35))}
.k1{font-size:calc(var(--f)*118px);font-weight:800;color:var(--yz);line-height:.95}
.k2{font-size:calc(var(--f)*118px);font-weight:800;color:var(--ac);line-height:.95;margin-top:8px}
.satir{display:flex;align-items:flex-end;gap:26px}
.no{font-size:calc(var(--f)*220px);font-weight:800;color:var(--ac);line-height:.78}
.ab{font-size:calc(var(--f)*86px);font-weight:800;color:var(--yz);line-height:.95;padding-bottom:6px}
.am{font-size:calc(var(--f)*44px);color:%(alt)s;font-weight:500;line-height:1.32;margin-top:26px}
.telk{display:inline-flex;align-items:center;gap:16px;margin-top:40px;background:var(--ac);color:%(etr)s;border-radius:24px;
  padding:22px 36px;font-size:54px;font-weight:700;letter-spacing:2px;animation:nabiz 1s 13s infinite}
.tirnak{font-size:240px;line-height:.55;height:100px;color:var(--ac);font-weight:800}
.damga{display:inline-block;font-family:'Barlow Condensed',sans-serif;font-weight:800;font-size:calc(var(--f)*170px);letter-spacing:6px;
  border:12px solid;border-radius:30px;padding:0 44px;background:rgba(255,255,255,.08);animation:damga .6s 4.35s both cubic-bezier(.3,1.4,.5,1)}
.dev{font-size:calc(var(--f)*300px);font-weight:800;color:var(--ac);line-height:.85;letter-spacing:-4px;display:flex;align-items:baseline}
.birim{font-size:.36em;margin-left:18px;color:var(--yz);letter-spacing:0}
.ab2{display:flex;gap:40px;height:100%%;padding-top:10px}
.kart{flex:1 1 0;min-width:0;background:#fff;border-radius:40px;position:relative;display:flex;flex-direction:column;padding:70px 26px 30px;
  box-shadow:0 30px 50px rgba(0,0,0,.3)}
.kart:nth-child(1){animation:gir .5s 3.7s both}
.kart:nth-child(2){animation:gir .5s 4.1s both}
.harf{position:absolute;top:-46px;left:50%%;transform:translateX(-50%%);width:104px;height:104px;border-radius:50%%;background:var(--ac);
  color:#fff;font-weight:800;font-size:64px;display:flex;align-items:center;justify-content:center;border:8px solid #fff}
.kg{flex:1;min-height:0;display:flex;align-items:center;justify-content:center}
.kg img{max-width:100%%;max-height:100%%;object-fit:contain}
.kg svg{width:100%%;height:auto}
.ket{font-size:38px;font-weight:700;color:#12203a;text-align:center;margin-top:16px;line-height:1.15}
.geri{position:absolute;left:50%%;top:50%%;width:200px;height:200px;margin:-100px 0 0 -100px;pointer-events:none}
.geri span{position:absolute;inset:0;border-radius:50%%;background:#12203a;color:#fff;border:10px solid var(--ac);
  font-size:130px;font-weight:800;display:flex;align-items:center;justify-content:center;opacity:0}
.geri span:nth-child(1){animation:say 1s 7.6s both}
.geri span:nth-child(2){animation:say 1s 8.6s both}
.geri span:nth-child(3){animation:say 1s 9.6s both}
.ust{font-weight:700;letter-spacing:5px;font-size:28px;color:var(--ac);margin-bottom:16px}
.chips{display:flex;flex-wrap:wrap;gap:16px;margin-top:30px}
.chip{background:var(--ac);color:%(etr)s;border-radius:999px;padding:12px 28px;font-weight:800;font-size:calc(var(--f)*42px);letter-spacing:1px}
.urun{position:relative;height:100%%;display:flex;align-items:center;justify-content:center}
.urun:before{content:'';position:absolute;width:640px;height:640px;border-radius:50%%;background:rgba(255,255,255,.14)}
.ui{position:relative;max-width:86%%;max-height:80%%;min-width:62%%;object-fit:contain;filter:drop-shadow(0 40px 50px rgba(0,0,0,.45))}
.ukart{position:relative;width:640px;height:640px;background:#fff;border-radius:44px;padding:36px;
  box-shadow:0 40px 70px rgba(0,0,0,.35);display:flex;align-items:center;justify-content:center}
.ukart img{max-width:100%%;max-height:100%%;object-fit:contain}
.fkart{width:100%%;height:100%%;background:#fff;border-radius:40px;padding:34px;box-shadow:0 30px 50px rgba(0,0,0,.3);
  display:flex;align-items:center;justify-content:center;overflow:hidden}
.fkart img{max-width:100%%;max-height:100%%;object-fit:contain;border-radius:18px}
.ukatar{display:flex;gap:26px;height:100%%;align-items:center}
.ukatar .fkart{flex:1 1 0;min-width:0;height:auto;aspect-ratio:1;padding:18px;border-radius:30px;animation:pop .5s both}
.ukatar .k1{transform:translateY(-40px)}
.mlogo{position:absolute;right:30px;top:20px;background:#fff;border-radius:18px;padding:16px 24px;display:flex;
  box-shadow:0 12px 30px rgba(0,0,0,.25);animation:pop .5s 3.9s both}
.md{display:flex;align-items:center;gap:22px;font-size:calc(var(--f)*48px);font-weight:600;color:var(--yz);margin-top:18px}
.tik{flex:none;width:62px;height:62px;border-radius:50%%;background:var(--ac);color:%(etr)s;display:flex;align-items:center;
  justify-content:center;font-size:36px;font-weight:800}
""" % dict(sure='%.2f' % sure, ac=ac, yz=yz, z1=z1, z2=z2, alt=alt, etr='#12203a' if ac in ('#FDE047', '#ffd23f') else '#ffffff')
    bc = 'rgba(242,137,47,.16)' if koyu else 'rgba(255,255,255,.09)'
    blobs = ('<div class="blob" style="left:-120px;top:520px;width:520px;height:520px;background:%s"></div>'
             '<div class="blob" style="right:-160px;top:1280px;width:600px;height:600px;background:%s"></div>' % (bc, bc))
    govde = ('<div class="bg"></div>%s<div class="st"></div><div class="ilerleme"></div>'
             '<img class="logo" src="%s">%s%s<script>%s</script>' % (blobs, logo, etk, parca, _JS))
    return sayfa(W, H, govde, css, z1)


_FRAME = r'''
import sys, json, subprocess
from playwright.sync_api import sync_playwright
html, out, sure, fps = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4])
harita = json.loads(sys.argv[5]) if len(sys.argv) > 5 else None   # [[n0,n1,r0,r1], ...] saniye
def nominal(r):
    if not harita:
        return r
    for n0, n1, r0, r1 in harita:
        if r < r1 or (n0, n1, r0, r1) == tuple(harita[-1]):
            d = r - r0; h = (n1 - n0) - 0.4
            if d <= h: return n0 + d                     # giriş ve iç animasyonlar normal hızda
            if r >= r1 - 0.4: return n1 - (r1 - r)       # çıkış animasyonu
            return n0 + h                                # ses bitene kadar bekle
    return harita[-1][1]
n = int(sure * fps)
ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(fps), '-i', '-',
    '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest',
    '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p',
    '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
JS = """([r, t]) => { const G = new Set(['cizgi','kay','bar','yuz','nabiz']);
  document.getAnimations().forEach(a => { a.pause(); a.currentTime = G.has(a.animationName) ? r : t; }); window.zaman(t); }"""
with sync_playwright() as pw:
    b = pw.chromium.launch(args=['--force-color-profile=srgb', '--font-render-hinting=none'])
    pg = b.new_page(viewport={'width': 1080, 'height': 1920}, device_scale_factor=1)
    pg.goto('file://' + html); pg.wait_for_function('window.__hazir === true'); pg.wait_for_timeout(300)
    for i in range(n):
        r = i / fps
        pg.evaluate(JS, [r * 1000.0, nominal(r) * 1000.0])
        ff.stdin.write(pg.screenshot(type='jpeg', quality=92, clip={'x': 0, 'y': 0, 'width': 1080, 'height': 1920}))
    b.close()
ff.stdin.close(); sys.exit(ff.wait())
'''


def nominal_segmentler(d, fmt='reels'):
    """Videonun bölümleri (nominal saniye): [(t0, t1), ...] — kapanış dahil."""
    seg = [(x['t0'], x['t1']) for x in SEG[fmt](d)]
    return seg + [(seg[-1][1], 15.0)]


def reels_render(d, out_mp4, sure=15.0, fps=30, fmt='reels', harita=None, ses=None):
    """harita: [[n0,n1,r0,r1],...] (seslendirmeye göre uzatılmış zaman), ses: videoya eklenecek wav/mp3."""
    import json
    out_mp4 = pathlib.Path(out_mp4).resolve()
    tmp = out_mp4.with_name(out_mp4.stem + '.tmp.mp4')
    html = out_mp4.with_suffix('.html')
    html.write_text(reels_html(d, fmt, sure), encoding='utf-8')
    sc = pathlib.Path(tempfile.gettempdir()) / '_reels_frame.py'
    sc.write_text(_FRAME, encoding='utf-8')
    arg = [sys.executable, str(sc), str(html), str(tmp), str(sure), str(fps)]
    if harita:
        arg.append(json.dumps(harita))
    subprocess.run(arg, check=True)
    if ses:
        tmp2 = out_mp4.with_name(out_mp4.stem + '.tmp2.mp4')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(tmp), '-i', str(ses), '-map', '0:v', '-map', '1:a',
                        '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-t', '%.3f' % sure, '-movflags', '+faststart', str(tmp2)], check=True)
        tmp.unlink(); tmp = tmp2
    tmp.rename(out_mp4)
    return out_mp4


def reels_kare(d, t_ms, out_jpg, fmt='reels'):
    """Videonun belli an(lar)ını JPEG olarak verir (kontrol ve kapak için).
    t_ms tek sayı ya da liste olabilir; listede out_jpg içindeki {t} yerine an yazılır."""
    anlar = t_ms if isinstance(t_ms, (list, tuple)) else [t_ms]
    html = pathlib.Path(str(out_jpg).replace('{t}', 'x')).resolve().with_suffix('.kare.html')
    html.write_text(reels_html(d, fmt), encoding='utf-8')
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=['--force-color-profile=srgb', '--font-render-hinting=none'])
        pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        pg.goto('file://' + str(html)); pg.wait_for_function('window.__hazir === true'); pg.wait_for_timeout(300)
        out = []
        for t in anlar:
            pg.evaluate('t => { document.getAnimations().forEach(a => { a.pause(); a.currentTime = t; }); window.zaman(t); }', t)
            p = str(out_jpg).replace('{t}', str(t))
            pg.screenshot(path=p, type='jpeg', quality=92); out.append(p)
        b.close()
    html.unlink()
    return out[0] if not isinstance(t_ms, (list, tuple)) else out


# ================================================================ üretim
SLAYT = {'tahmin': tahmin_slayt, 'rakam': rakam_slayt, 'vitrin': vitrin_slayt,
         'cizim': cizim_slayt, 'hizmet': hizmet_slayt}

_SHOT = r'''
import sys
from playwright.sync_api import sync_playwright
jobs = eval(sys.argv[1])
with sync_playwright() as pw:
    b = pw.chromium.launch(args=['--force-color-profile=srgb','--font-render-hinting=none'])
    for html, jpg, W, H in jobs:
        pg = b.new_page(viewport={'width':W,'height':H}, device_scale_factor=1)
        pg.goto('file://'+html); pg.wait_for_timeout(700)
        pg.screenshot(path=jpg, type='jpeg', quality=92, clip={'x':0,'y':0,'width':W,'height':H})
        pg.close()
    b.close()
'''


def _shoot(items, klasor):
    """items: [(ad, html, W, H)] -> [jpg yolları]"""
    klasor = pathlib.Path(klasor).resolve(); klasor.mkdir(parents=True, exist_ok=True)
    jobs = []
    for ad, html, W, H in items:
        hp = klasor / (ad + '.html'); hp.write_text(html, encoding='utf-8')
        jobs.append((str(hp), str(klasor / (ad + '.jpg')), W, H))
    sc = pathlib.Path(tempfile.gettempdir()) / '_shot2.py'; sc.write_text(_SHOT, encoding='utf-8')
    subprocess.run([sys.executable, str(sc), repr(jobs)], check=True)
    for hp, *_ in jobs:
        pathlib.Path(hp).unlink()
    return [j[1] for j in jobs]


def uret(gun, klasor, slug, ses=None, parcalar=None):
    """gun: {'format': ..., 'veri': {...}} — bkz. takvim.json.
    1080x1920 Reels videosu üretir; aynı video hikaye olarak da paylaşılır.
    ses: ElevenLabs seslendirmesi (mp3/wav). Verilirse bölümler sese göre uzar, yazılar cümlelerle eşleşir."""
    f, d = gun['format'], gun['veri']
    if f == 'cizim':  # eski statik format artık adım Reels'i olarak işlenir
        f = 'reels'
    k = pathlib.Path(klasor).resolve(); k.mkdir(parents=True, exist_ok=True)
    if ses and parcalar is None:  # sesin yanındaki .json'da kelime zamanlarından çıkarılmış bölümler olabilir
        import json as _j
        js = pathlib.Path(ses).with_suffix('.json')
        if js.exists():
            parcalar = _j.loads(js.read_text(encoding='utf-8')).get('parcalar')
    if ses:
        import seslendirme as S
        harita, sure, mix = S.hazirla(ses, nominal_segmentler(d, f), k / (slug + '_ses.wav'), parcalar)
        mp4 = reels_render(d, k / (slug + '.mp4'), sure=sure, fmt=f, harita=harita, ses=mix)
        pathlib.Path(mix).unlink(missing_ok=True)
    else:
        mp4 = reels_render(d, k / (slug + '.mp4'), fmt=f)
    (k / (slug + '.html')).unlink(missing_ok=True)
    cover = reels_kare(d, 1500 if f != 'mit' else 2000, k / (slug + '_kapak.jpg'), fmt=f)
    return {'feed': [], 'story': None, 'video': str(mp4), 'cover': str(cover)}


def kontrol(gun, klasor, slug):
    """Videonun kritik anlarını JPEG olarak çıkarır (görsel kontrol için)."""
    f = gun['format'] if gun['format'] != 'cizim' else 'reels'
    k = pathlib.Path(klasor).resolve(); k.mkdir(parents=True, exist_ok=True)
    return reels_kare(gun['veri'], KONTROL[f], k / (slug + '_kontrol_{t}.jpg'), fmt=f)
