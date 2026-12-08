#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Fethiye Akü sosyal medya üretim motoru.

Kullanım:
    import sys; sys.path.insert(0, '/mnt/user-data/outputs/_fethiyeaku_kit')
    from brandkit import Post, ICON, render_all

    p = Post(
        badge=('AGM', 'START-STOP', 'TEKNOLOJİSİ'),
        dealer=('logo-bosch.png', 'BÖLGE BAYİİ'),
        kicker='S5 A08 · AGM 70AH',
        h1='START-STOP\'UN', h2='EN ÜST SINIFI',
        sub='Cam elyaf teknolojisi <o>|</o> Sızdırmaz yapı',
        specs=[('12V','VOLTAJ'), ('70Ah','KAPASİTE'), ('760A','MARŞ GÜCÜ')],
        feats=[(ICON['cycle'],'YÜKSEK','ÇEVRİM ÖMRÜ'),
               (ICON['shield'],'SIZDIRMAZ','GÜVENLİ YAPI')],
        hero='urun-bosch-s5a08.png',
    )
    render_all(p, 'FethiyeAku_Bosch_S5A08_AGM')

Yerleşim akışkandır (flexbox): bloklar üst üste binmez, hangi blokları
koyarsan koy boşluk kendiliğinden dengelenir.
"""
import base64, pathlib, subprocess, sys, textwrap

KIT = pathlib.Path(__file__).resolve().parent
ASSETS = KIT / 'assets'
OUT = pathlib.Path('/mnt/user-data/outputs')

NAVY = '#12203a'
ORANGE = '#F2892F'
TEL = '0850 259 00 48'


def b64(p):
    return base64.b64encode(pathlib.Path(p).read_bytes()).decode()


def asset(name):
    """assets/ içindeki dosyayı data-URI olarak döndürür."""
    p = ASSETS / name
    mime = 'image/jpeg' if p.suffix.lower() in ('.jpg', '.jpeg') else 'image/png'
    return 'data:%s;base64,%s' % (mime, b64(p))


def asset_ratio(name):
    from PIL import Image
    im = Image.open(ASSETS / name)
    return im.width / im.height


def font_css():
    return (KIT / 'fontcss.txt').read_text(encoding='utf-8')


# --------------------------------------------------------------- ikonlar
_S = '<svg viewBox="0 0 92 84" fill="none" xmlns="http://www.w3.org/2000/svg" %s>%s</svg>'
_W = 'stroke="#ffffff" stroke-width="6" stroke-linecap="round"'

ICON = {
 'gauge':   _S % (_W, '<path d="M12 62a34 34 0 1 1 68 0"/><path d="M46 62L66 36" stroke="#F2892F" stroke-width="7"/>'
                      '<circle cx="46" cy="62" r="6" fill="#F2892F" stroke="none"/>'),
 'clock':   _S % (_W, '<circle cx="46" cy="42" r="30"/><path d="M46 42V24"/><path d="M46 42l14 9" stroke="#F2892F"/>'),
 'pin':     _S % (_W, '<path d="M46 76s24-24 24-42a24 24 0 1 0-48 0c0 18 24 42 24 42z" stroke-linejoin="round"/>'
                      '<circle cx="46" cy="33" r="9" fill="#F2892F" stroke="none"/>'),
 'tools':   _S % (_W, '<path d="M58 16a14 14 0 0 0-18 18L20 54a7 7 0 0 0 10 10l20-20a14 14 0 0 0 18-18l-11 11-8-8 9-13z" '
                      'stroke-linejoin="round"/><circle cx="25" cy="59" r="3" fill="#F2892F" stroke="none"/>'),
 'cycle':   _S % (_W, '<path d="M76 42a30 30 0 1 1-9-21.4"/><path d="M70 10v14H56" stroke="#F2892F"/>'
                      '<path d="M50 30l-12 18h10l-3 14 14-20H48z" fill="#F2892F" stroke="none"/>'),
 'shield':  _S % (_W, '<path d="M46 8l26 10v20c0 17-11 30-26 38-15-8-26-21-26-38V18z" stroke-linejoin="round"/>'
                      '<path d="M34 41l9 9 16-17" stroke="#F2892F"/>'),
 'battery': _S % ('stroke="#ffffff" stroke-width="5"',
                      '<rect x="8" y="20" width="66" height="50" rx="8"/>'
                      '<rect x="22" y="10" width="14" height="10" fill="#ffffff" stroke="none"/>'
                      '<rect x="50" y="10" width="14" height="10" fill="#F2892F" stroke="none"/>'
                      '<rect x="22" y="34" width="10" height="22" fill="#ffffff" stroke="none"/>'
                      '<rect x="38" y="34" width="10" height="22" fill="#ffffff" stroke="none"/>'
                      '<rect x="54" y="34" width="10" height="22" fill="#F2892F" stroke="none"/>'),
 'copper':  _S % ('stroke="#ffffff" stroke-width="5" stroke-linecap="round"',
                      '<circle cx="46" cy="42" r="30"/><g stroke="#F2892F" stroke-width="4"><circle cx="46" cy="42" r="18"/>'
                      '<path d="M46 24v36M28 42h36M33 29l26 26M59 29L33 55"/></g>'),
 'section': _S % (_W, '<rect x="12" y="30" width="68" height="26" rx="13"/>'
                      '<path d="M12 18h68M12 12v12M80 12v12" stroke="#F2892F" stroke-width="4"/>'
                      '<path d="M34 36v14M46 36v14M58 36v14" stroke="#F2892F" stroke-width="5"/>'),
 'sine':    _S % ('stroke="#ffffff" stroke-width="5" stroke-linecap="round"',
                      '<path d="M8 42h76" stroke-opacity="0.30"/><path d="M10 42q11-30 22 0t22 0 22 0" stroke="#F2892F" stroke-width="7"/>'),
 'blade':   _S % ('stroke="#ffffff" stroke-width="5" stroke-linecap="round"',
                      '<path d="M12 58C26 58 40 52 56 36" stroke-width="7"/><path d="M56 36l14-12" stroke="#F2892F" stroke-width="7"/>'
                      '<path d="M20 70h52" stroke-opacity="0.35"/>'),
 'clip':    _S % ('stroke="#ffffff" stroke-width="5" stroke-linecap="round"',
                      '<rect x="14" y="30" width="26" height="24" rx="6"/><rect x="52" y="30" width="26" height="24" rx="6" stroke="#F2892F"/>'
                      '<path d="M40 42h12" stroke="#F2892F" stroke-width="6"/>'),
 'startstop': _S % (_W, '<path d="M28 24a24 24 0 1 0 36 0" stroke="#F2892F"/><path d="M46 12v26" stroke="#F2892F"/>'
                      '<path d="M20 74h52" stroke-opacity="0.45"/>'),
 'calendar':_S % ('stroke="#ffffff" stroke-width="5" stroke-linejoin="round"',
                      '<rect x="14" y="18" width="64" height="54" rx="8"/><path d="M14 34h64"/>'
                      '<path d="M30 12v12M62 12v12" stroke-linecap="round"/>'
                      '<rect x="52" y="46" width="16" height="14" rx="3" fill="#F2892F" stroke="none"/>'),
 'bolt':    _S % ('stroke="#ffffff" stroke-width="5" stroke-linejoin="round"',
                      '<rect x="16" y="14" width="60" height="56" rx="10"/>'
                      '<path d="M52 24L36 48h12l-4 14 16-24H48z" fill="#F2892F" stroke="none"/>'),
 'steps':   _S % (_W, '<path d="M14 22h64M14 42h64M14 62h40"/><circle cx="76" cy="62" r="8" fill="#F2892F" stroke="none"/>'),
 'sun':     _S % ('stroke="#F2892F" stroke-width="6" stroke-linecap="round"',
                      '<circle cx="46" cy="42" r="18" fill="#F2892F" stroke="none"/>'
                      '<path d="M46 10v10M46 64v10M14 42h10M68 42h10M23 19l7 7M62 58l7 7M69 19l-7 7M30 58l-7 7"/>'),
 'snow':    _S % ('stroke="#ffffff" stroke-width="5" stroke-linecap="round"',
                      '<path d="M46 12v60M20 27l52 30M72 27L20 57"/>'
                      '<path d="M38 20l8 8 8-8M38 64l8-8 8 8" stroke="#F2892F"/>'),
 'rain':    _S % ('stroke="#ffffff" stroke-width="5" stroke-linecap="round"',
                      '<path d="M26 44a16 16 0 0 1 2-31 20 20 0 0 1 37 6 14 14 0 0 1-3 27z" stroke-linejoin="round"/>'
                      '<path d="M32 56l-4 14M48 56l-4 14M64 56l-4 14" stroke="#F2892F"/>'),
 'phone':   _S % (_W, '<rect x="28" y="8" width="36" height="68" rx="8"/><path d="M40 64h12" stroke="#F2892F"/>'),
}

# --------------------------------------------------------------- telefon ikonu
PHONE_SVG = ('<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="#F2892F">'
             '<path d="M6.6 10.8c1.1 2.2 2.9 4 5.1 5.1l1.7-1.7c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.5.6.6 0 1 .4 1 1V19c0 '
             '.6-.4 1-1 1C9.9 20 4 14.1 4 6.9c0-.6.4-1 1-1h3.4c.6 0 1 .4 1 1 0 1.2.2 2.4.6 3.5.1.3 0 .7-.2 1l-1.7 1.7z"/></svg>')

BASE_CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{background:#0d1526}
.canvas{position:relative;overflow:hidden;background:#12203a;font-family:Barlow,Helvetica,sans-serif;
  display:flex;flex-direction:column;align-items:center;}
.bg{position:absolute;inset:0;background:
  radial-gradient(120% 55% at 50% 6%, rgba(31,58,110,0.60) 0%, rgba(18,32,58,0) 70%),
  linear-gradient(180deg,#16274a 0%,#101c33 52%,#0b1324 100%);}
.strip{position:absolute;top:0;left:0;width:100%;z-index:3;
  background:linear-gradient(90deg,#1f3a6e 0%,#1f3a6e 55%,#F2892F 55%,#F2892F 100%);}
.badge{position:absolute;display:flex;flex-direction:column;align-items:center;gap:10px;z-index:3}
.badge .box{display:flex;align-items:center;justify-content:center;border:3px solid #fff;transform:skewX(-12deg)}
.badge .box span{font-family:'Barlow Condensed',sans-serif;font-weight:800;letter-spacing:1px;color:#fff;transform:skewX(12deg)}
.badge .lbl{text-align:center;line-height:1.15}
.badge .lbl .a{font-weight:700;color:#fff;letter-spacing:1px}
.badge .lbl .b{font-weight:400;color:rgba(255,255,255,0.78);letter-spacing:1px}
.flow{position:relative;z-index:2;flex:1 1 0;min-height:0;width:100%;display:flex;flex-direction:column;align-items:center}
.flow > *:not(.herowrap){flex-shrink:0}
.dealer{display:flex;flex-direction:column;align-items:center}
.dealer .lb{font-weight:700;color:rgba(255,255,255,0.80);letter-spacing:5px}
.head{display:flex;flex-direction:column;align-items:center;width:100%}
.kicker{font-family:'Barlow Condensed',sans-serif;font-weight:600;color:#fff;text-transform:uppercase;text-align:center}
.h1{font-family:'Barlow Condensed',sans-serif;font-weight:800;color:#fff;text-transform:uppercase;
  text-align:center;text-wrap:balance;line-height:0.94;letter-spacing:1px}
.rule{background:#F2892F;border-radius:2px}
.sub{font-weight:500;color:rgba(255,255,255,0.92);text-align:center}
.specs{display:flex;align-items:stretch;border:2px solid rgba(255,255,255,0.14);border-radius:18px;overflow:hidden;
  background:linear-gradient(180deg,rgba(255,255,255,0.06) 0%,rgba(255,255,255,0.02) 100%)}
.specs .cell{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center}
.specs .cell + .cell{border-left:2px solid rgba(255,255,255,0.12)}
.specs .v{font-family:'Barlow Condensed',sans-serif;font-weight:800;color:#fff;line-height:1;letter-spacing:1px}
.specs .k{font-weight:600;color:rgba(255,255,255,0.55);letter-spacing:3px;text-transform:uppercase}
.feats{display:flex;justify-content:center}
.feat{display:flex;align-items:center;flex-direction:row}
.feat .t{line-height:1.15;text-align:left}
.feat .t .a{font-weight:700;color:#F2892F;letter-spacing:1px}
.feat .t .b{font-weight:400;color:#fff}
.herowrap{flex:1 1 0;width:100%;position:relative;min-height:0}
.glow{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);border-radius:50%;
  background:radial-gradient(closest-side, rgba(242,137,47,0.20) 0%, rgba(242,137,47,0) 100%);}
.hero{position:absolute;top:0;bottom:0;left:14%;width:72%;height:100%;object-fit:contain;object-position:50% 55%;
  display:block;filter:drop-shadow(0 28px 36px rgba(0,0,0,0.58))}
.shadow{position:absolute;left:50%;transform:translateX(-50%);border-radius:50%;
  background:radial-gradient(closest-side, rgba(0,0,0,0.58) 0%, rgba(0,0,0,0) 100%)}
.rows{display:flex;flex-direction:column;align-items:center;width:100%}
.row{display:flex;align-items:center;position:relative;overflow:hidden;
  background:rgba(255,255,255,0.045);border:2px solid rgba(255,255,255,0.10);border-radius:18px}
.row .bar{position:absolute;left:0;top:0;bottom:0;width:7px;background:#F2892F}
.row .no{font-family:'Barlow Condensed',sans-serif;font-weight:800;color:#F2892F;line-height:1;flex:0 0 auto;text-align:center}
.row .sep{width:2px;align-self:stretch;background:rgba(255,255,255,0.14);flex:0 0 auto}
.row .tt{font-family:'Barlow Condensed',sans-serif;font-weight:700;color:#fff;letter-spacing:1px;
  text-transform:uppercase;line-height:1.05}
.row .dd{font-weight:400;color:rgba(255,255,255,0.72);line-height:1.3}
.foot{display:flex;flex-direction:column;align-items:center;z-index:2;flex-shrink:0}
.foot .tel{display:flex;align-items:center;font-weight:600;letter-spacing:2px;color:#fff}
"""

# --------------------------------------------------------------- ölçüler
DIM = {
 '9x16': dict(W=1080, H=1920, strip=14, pad=100,
              pad_top=96, pad_bot=64,
              bt=96, br=72, bbw=170, bbh=96, bbfs=40, bl1=24, bl2=22,
              deal_h=58, deal_fs=24, deal_gap=18,
              kicker=52, h1=100, rule_w=180, rule_h=6, sub=34,
              sp_w=880, sp_h=164, sp_v=64, sp_k=22,
              feat_ic=88, feat_fs=25, feat_gap=112,
              row_w=900, row_h=150, row_gap=24, row_pad=34, row_no=62, row_tt=40, row_dd=27,
              gap=22, logo=205, tel=46, fgap=26),
 '4x5':  dict(W=1080, H=1350, strip=12, pad=76,
              pad_top=62, pad_bot=44,
              bt=62, br=56, bbw=146, bbh=82, bbfs=34, bl1=20, bl2=19,
              deal_h=44, deal_fs=18, deal_gap=14,
              kicker=42, h1=76, rule_w=150, rule_h=5, sub=27,
              sp_w=800, sp_h=122, sp_v=48, sp_k=17,
              feat_ic=62, feat_fs=22, feat_gap=70,
              row_w=890, row_h=108, row_gap=16, row_pad=26, row_no=48, row_tt=31, row_dd=21,
              gap=16, logo=126, tel=33, fgap=18),
}


def _o(s):
    """<o>...</o> -> turuncu"""
    return (s or '').replace('<o>', '<span style="color:%s">' % ORANGE).replace('</o>', '</span>')


class Post:
    """Bir gönderinin içeriği. Kullanılmayan alanları boş bırak."""
    def __init__(self, kicker='', h1='', h2='', sub='',
                 badge=None, dealer=None, specs=None, feats=None,
                 hero=None, hero_svg=None, rows=None, title=''):
        self.kicker, self.h1, self.h2, self.sub = kicker, h1, h2, sub
        self.badge = badge        # ('AGM', 'ÜST SATIR', 'ALT SATIR')
        self.dealer = dealer      # ('logo-bosch.png', 'BÖLGE BAYİİ')
        self.specs = specs        # [('12V','VOLTAJ'), ...]  2-3 adet
        self.feats = feats        # [(ICON['x'],'A','B'), ...]  2 adet
        self.hero = hero          # 'urun-xxx.png'
        self.hero_svg = hero_svg  # ham SVG dizesi
        self.rows = rows          # [('BAŞLIK','açıklama'), ...]  numaralı liste
        self.title = title


def build(p, fmt):
    d = DIM[fmt]
    W, H, g = d['W'], d['H'], d['gap']
    parts = []

    if p.badge:
        v, a, b = p.badge
        parts.append(
            '<div class="badge" style="top:%dpx;right:%dpx">'
            '<div class="box" style="width:%dpx;height:%dpx"><span style="font-size:%dpx">%s</span></div>'
            '<div class="lbl"><div class="a" style="font-size:%dpx">%s</div>'
            '<div class="b" style="font-size:%dpx">%s</div></div></div>'
            % (d['bt'], d['br'], d['bbw'], d['bbh'], d['bbfs'], v, d['bl1'], a, d['bl2'], b))

    flow = []
    if p.badge and not p.dealer:
        # rozet sag ustte; baslik onun altindan baslasin
        flow.append('<div style="height:%dpx;flex-shrink:0"></div>' % (d['bbh'] + 64))
    if p.dealer:
        logo, lbl = p.dealer
        r = asset_ratio(logo)
        flow.append('<div class="dealer" style="margin-bottom:%dpx">'
                    '<img src="%s" style="height:%dpx;width:%dpx;display:block">'
                    '<div class="lb" style="font-size:%dpx;margin-top:%dpx">%s</div></div>'
                    % (g + 14, asset(logo), d['deal_h'], int(d['deal_h'] * r), d['deal_fs'], d['deal_gap'], lbl))

    text_only = not (p.hero or p.hero_svg or p.rows or p.specs or p.feats)
    if text_only:
        flow.append('<div style="flex:1 1 0"></div>')
    hs = d['h1'] * (1.7 if text_only else 1)
    h1 = p.h1
    if p.h2:
        h1 += '<br><span style="color:%s">%s</span>' % (ORANGE, p.h2)
    head = ['<div class="head" style="padding:0 %dpx;gap:%dpx">' % (d['pad'], g - 8)]
    if p.kicker:
        head.append('<div class="kicker" style="font-size:%dpx;letter-spacing:3px">%s</div>'
                    % (d['kicker'], _o(p.kicker)))
    head.append('<div class="h1" style="font-size:%dpx">%s</div>' % (hs, h1))
    head.append('<div class="rule" style="width:%dpx;height:%dpx;margin-top:%dpx"></div>'
                % (d['rule_w'], d['rule_h'], g - 8))
    if p.sub:
        head.append('<div class="sub" style="font-size:%dpx;margin-top:%dpx">%s</div>'
                    % (d['sub'], g - 6, _o(p.sub)))
    head.append('</div>')
    flow.append(''.join(head))
    head_idx = len(flow)

    if p.specs:
        cells = ''.join('<div class="cell" style="gap:%dpx"><div class="v" style="font-size:%dpx">%s</div>'
                        '<div class="k" style="font-size:%dpx">%s</div></div>' % (g - 8, d['sp_v'], v, d['sp_k'], k)
                        for v, k in p.specs)
        flow.append('<div class="specs" style="width:%dpx;height:%dpx;margin-top:%dpx">%s</div>'
                    % (d['sp_w'], d['sp_h'], g + 14, cells))

    if p.feats:
        ic, ih = d['feat_ic'], int(d['feat_ic'] * 84 / 92)
        fs = ''.join('<div class="feat" style="gap:18px">'
                     '<div style="width:%dpx;height:%dpx;flex:0 0 auto">%s</div>'
                     '<div class="t" style="font-size:%dpx"><div class="a">%s</div><div class="b">%s</div></div></div>'
                     % (ic, ih, svg.replace('<svg ', "<svg width='100%' height='100%' "), d['feat_fs'], a, b)
                     for svg, a, b in p.feats)
        flow.append('<div class="feats" style="gap:%dpx;margin-top:%dpx">%s</div>' % (d['feat_gap'], g + 14, fs))

    if p.rows:
        rs = []
        for i, (t, s) in enumerate(p.rows):
            rs.append('<div class="row" style="width:%dpx;height:%dpx;padding:0 %dpx 0 %dpx;margin-top:%dpx">'
                      '<div class="bar"></div>'
                      '<div class="no" style="font-size:%dpx;width:%dpx">%d</div>'
                      '<div class="sep" style="margin:%dpx 26px"></div>'
                      '<div style="flex:1"><div class="tt" style="font-size:%dpx">%s</div>'
                      '<div class="dd" style="font-size:%dpx;margin-top:6px">%s</div></div></div>'
                      % (d['row_w'], d['row_h'], d['row_pad'], d['row_pad'] + 10,
                         (d['row_gap'] if i else g + 14),
                         d['row_no'], int(d['row_no'] * 1.05), i + 1,
                         int(d['row_h'] * 0.20), d['row_tt'], t, d['row_dd'], s))
        flow.append('<div class="rows">%s</div>' % ''.join(rs))

    if p.hero or p.hero_svg:
        if p.hero_svg:
            inner = ('<div class="hero">%s</div>'
                     % p.hero_svg.replace('<svg ', "<svg width='100%' height='100%' preserveAspectRatio='xMidYMid meet' "))
        else:
            inner = '<img class="hero" src="%s" alt="">' % asset(p.hero)
        flow.append('<div class="herowrap" style="margin-top:%dpx">'
                    '<div class="glow" style="width:%dpx;height:%dpx"></div>%s</div>'
                    % (g + 10, int(W * 0.78), int(W * 0.40), inner))
    elif text_only:
        flow.append('<div style="flex:1.2 1 0"></div>')
    else:
        # gorsel yoksa: baslik ustte kalir, kalan bloklar alt alanda ortalanir
        flow.insert(head_idx, '<div style="flex:0.7 1 0"></div>')
        flow.append('<div style="flex:1 1 0"></div>')

    foot = ('<div class="foot" style="gap:%dpx;margin-top:%dpx">'
            '<img src="%s" style="height:%dpx;display:block">'
            '<div class="tel" style="font-size:%dpx;gap:%dpx">%s<span>%s</span></div></div>'
            % (d['fgap'], g + 10, asset('logo-fethiyeaku.png'), d['logo'],
               d['tel'], int(d['tel'] * 0.42), PHONE_SVG.format(s=d['tel']), TEL))

    return """<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8"><title>%s</title>
<style>
%s
%s
</style></head><body>
<div class="canvas" style="width:%dpx;height:%dpx;padding:%dpx 0 %dpx">
  <div class="bg"></div>
  <div class="strip" style="height:%dpx"></div>
  %s
  <div class="flow">%s</div>
  %s
</div></body></html>""" % (p.title or 'Fethiye Akü', font_css(), BASE_CSS, W, H,
                           d['pad_top'], d['pad_bot'], d['strip'],
                           ''.join(parts), ''.join(flow), foot)


_SHOT = r'''
import pathlib, sys
from playwright.sync_api import sync_playwright
jobs = eval(sys.argv[1])
with sync_playwright() as pw:
    b = pw.chromium.launch(args=['--force-color-profile=srgb','--font-render-hinting=none'])
    for path, W, H in jobs:
        pg = b.new_page(viewport={'width':W,'height':H}, device_scale_factor=1)
        pg.goto('file://'+path); pg.wait_for_timeout(900)
        pg.screenshot(path=path.replace('.html','.png'), clip={'x':0,'y':0,'width':W,'height':H})
        pg.close()
    b.close()
'''


def render_all(p, slug):
    """İki formatı da HTML + PNG olarak /mnt/user-data/outputs içine yazar."""
    jobs = []
    for fmt in ('9x16', '4x5'):
        f = (OUT / ('%s_%s.html' % (slug, fmt))).resolve()
        f.write_text(build(p, fmt), encoding='utf-8')
        jobs.append((str(f), DIM[fmt]['W'], DIM[fmt]['H']))
    sc = pathlib.Path('/tmp/_shot.py'); sc.write_text(_SHOT, encoding='utf-8')
    subprocess.run([sys.executable, str(sc), repr(jobs)], check=True)
    return [j[0].replace('.html', '.png') for j in jobs]


def post_from_dict(d, title=''):
    """konular.json içindeki 'post' sözlüğünü Post nesnesine çevirir."""
    d = dict(d)
    if d.get('sahne'):
        sys.path.insert(0, str(KIT))
        from sahneler import SAHNE
        d['hero_svg'] = SAHNE[d.pop('sahne')]()
    if d.get('feats'):
        d['feats'] = [(ICON[i], a, b) for i, a, b in d['feats']]
    for k in ('badge', 'dealer'):
        if d.get(k):
            d[k] = tuple(d[k])
    for k in ('specs', 'rows'):
        if d.get(k):
            d[k] = [tuple(x) for x in d[k]]
    return Post(title=title, **d)


def render_jpeg(p, slug, outdir):
    """İki formatı üretir, Instagram için JPEG'e çevirir. {'4x5': path, '9x16': path} döndürür."""
    from PIL import Image
    global OUT
    old = OUT
    OUT = pathlib.Path(outdir).resolve(); OUT.mkdir(parents=True, exist_ok=True)
    try:
        pngs = render_all(p, slug)
    finally:
        OUT = old
    res = {}
    for png in pngs:
        fmt = '9x16' if png.endswith('_9x16.png') else '4x5'
        jpg = png[:-4] + '.jpg'
        Image.open(png).convert('RGB').save(jpg, 'JPEG', quality=92, optimize=True)
        res[fmt] = jpg
    return res
