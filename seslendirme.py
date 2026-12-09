"""ElevenLabs seslendirmesini video bölümlerine oturtur.

Seslendirme metni her bölüm için bir cümle grubu içerir ve bölümler arasında [pause] bulunur.
hazirla(ses, nominal) -> (harita, sure, mix_wav)
  harita: [[n0, n1, r0, r1], ...]  nominal bölüm -> gerçek (sese göre uzatılmış) süre
"""
import re, subprocess, pathlib

ONCE = 0.30      # yazı ekrana geldikten sonra konuşmanın başlama gecikmesi
SONRA = 0.45     # bölüm sonunda konuşmadan sonra kalan pay
KAPANIS = 1.6    # son bölümde konuşmadan sonra kalan pay


def _sure(dosya):
    o = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(dosya)],
                       capture_output=True, text=True, check=True)
    return float(o.stdout.strip())


def konusma_parcalari(ses, adet):
    """Sesi sessizliklerden 'adet' konuşma parçasına böler: [(bas, son), ...] saniye."""
    T = _sure(ses)
    o = subprocess.run(['ffmpeg', '-i', str(ses), '-af', 'silencedetect=noise=-38dB:d=0.22', '-f', 'null', '-'],
                       capture_output=True, text=True)
    bas = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', o.stderr)]
    son = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', o.stderr)]
    ses_ = list(zip(bas, son + [T] * (len(bas) - len(son))))
    ilk = ses_[0][1] if ses_ and ses_[0][0] < 0.05 else 0.0
    sonuncu = ses_[-1][0] if ses_ and ses_[-1][1] >= T - 0.05 else T
    ic = [(a, b) for a, b in ses_ if a > ilk + 0.1 and b < sonuncu - 0.1]
    if len(ic) < adet - 1:
        return None
    sec = sorted(sorted(ic, key=lambda x: x[1] - x[0], reverse=True)[:adet - 1])
    sinir = [ilk] + [x for a, b in sec for x in (a, b)] + [sonuncu]
    return [(sinir[2 * i], sinir[2 * i + 1]) for i in range(adet)]


def parcalar_kelimelerden(kelimeler):
    """ElevenLabs kelime zamanlarından ([{'text','start','end'}]) [pause] ile ayrılmış konuşma parçaları."""
    parca, cur = [], []
    for w in kelimeler:
        t = w['text']
        if t == '[pause]':
            if cur: parca.append((cur[0], cur[1])); cur = []
            continue
        if t.startswith('[') and t.endswith(']'):
            continue
        cur = [cur[0] if cur else w['start'], w['end']]
    if cur: parca.append((cur[0], cur[1]))
    return parca


def hazirla(ses, nominal, mix_yolu, parcalar=None):
    """parcalar: [(bas, son), ...] verilirse (ör. kelime zamanlarından) sessizlik tespiti yapılmaz."""
    parca = parcalar if parcalar and len(parcalar) == len(nominal) else konusma_parcalari(ses, len(nominal))
    if parca is None:  # bölünemezse: zamanı orantılı uzat, sesi baştan çal
        T = _sure(ses); toplam = max(15.0, T + ONCE + KAPANIS); k = toplam / 15.0
        harita = [[n0, n1, n0 * k, n1 * k] for n0, n1 in nominal]
        yer = [(0.0, T, ONCE)]
    else:
        harita, yer, r = [], [], 0.0
        for i, ((n0, n1), (a, b)) in enumerate(zip(nominal, parca)):
            pay = KAPANIS if i == len(nominal) - 1 else SONRA
            L = max(n1 - n0, ONCE + (b - a) + pay)
            harita.append([n0, n1, round(r, 3), round(r + L, 3)])
            yer.append((a, b, r + ONCE))
            r += L
        toplam = r
    f, ad = [], []
    for i, (a, b, t) in enumerate(yer):
        ms = int(t * 1000)
        f.append('[0:a]atrim=%.3f:%.3f,asetpts=PTS-STARTPTS,afade=t=in:d=0.03,adelay=%d|%d[p%d]' % (a, b, ms, ms, i))
        ad.append('[p%d]' % i)
    f.append('%samix=inputs=%d:normalize=0,apad,atrim=0:%.3f,loudnorm=I=-15:TP=-1.5:LRA=11[o]' % (''.join(ad), len(ad), toplam))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(ses), '-filter_complex', ';'.join(f), '-map', '[o]',
                    '-ar', '44100', '-ac', '2', str(mix_yolu)], check=True)
    return harita, round(toplam, 3), str(mix_yolu)
