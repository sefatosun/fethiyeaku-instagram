# Fethiye Akü — Günlük Instagram Görevi Kılavuzu (v3: her format Reels + Hikaye)

Bu dosya her sabah 08:45'te (Europe/Istanbul) çalışan görevin talimatıdır.
Görev sıfırdan başlayan bir oturumda çalışır; bu dosya dışında hiçbir şey hatırlamaz.

**Kural: Her gün tek bir Reels videosu üretilir; aynı video hem Reels (feed'de de görünür) hem hikaye olarak yayınlanır.**

## Depo düzeni

```
formatlar.py     video motoru: uret(gun, klasor, slug), kontrol(gun, klasor, slug), TEMALAR, TEMA_SIRASI, KONTROL
sahneler.py      renkli illüstrasyon kütüphanesi: SAHNE['ad']()
brandkit.py      eski statik kart motoru (artık kullanılmıyor; 'cizim' formatı 'reels' olarak işlenir)
fontcss.txt      gömülü Barlow / Barlow Condensed
takvim.json      günlük takvim (v3) — ESAS KAYNAK (9 Ara 2026 – 8 Oca 2027 yazılı)
konular.json     eski takvim (v1) — konu fikri havuzu olarak kullanılabilir, doğrudan yayınlanmaz
assets/          logolar ve ürün görselleri
gonderiler/      yayınlananlar: gonderiler/YYYY-MM-DD/<tarih>_<slug>.mp4 ve _kapak.jpg
KILAVUZ.md       bu dosya
```

Instagram: **fethiyeaku** — Windsor.ai connector `instagram`, account `17841437637328807`.

## Her sabahki adımlar

1. **Depoyu hazırla.** `sefatosun/fethiyeaku-instagram`'ı push erişimiyle ekle (add_repo, access "push") ve verilen komutla klonla. Chromium, Playwright ve ffmpeg hazırdır; `playwright install` çalıştırma.
2. **Bugünü belirle** (Europe/Istanbul, saat aracından).
3. **Bugün zaten paylaşıldı mı?** Windsor `get_fields` → `get_data` (connector `instagram`) ile son 3 günün `timestamp`, `media_type`, `media_caption` alanlarını oku. Bugün tarihli bir REELS/IMAGE/CAROUSEL_ALBUM varsa hiçbir şey yayınlama; "bugün zaten paylaşılmış" diye raporla ve bitir.
   `get_data` önbellekten gelebildiği için az önce çıkmış bir gönderiyi göstermeyebilir; kesin cevap için
   Windsor `get_action_history` (connector `instagram`, account `17841437637328807`) ile bugün
   `succeeded: true` dönen bir `create_video_post` var mı diye de bak.
4. **Günü seç** (`takvim.json`):
   - `index = (bugün − baslangic).gün`. Negatifse hiçbir şey yapma. `gunler[index]` varsa onu kullan
     (özel günler, ör. 31 Aralık yılbaşı, listede kendi yerinde yazılıdır).
   - Liste bittiyse "Liste bitince" bölümüne göre yeni gün yaz, `gunler` sonuna ekle.
5. **Üret.** `gonderiler/<tarih>/<tarih>_<slug>.mp4` zaten varsa (önceden üretilmiş, seslendirmesi içinde) onu kullan. Yoksa:
   ```python
   import sys, json, glob; sys.path.insert(0, '<depo>')
   import formatlar as F
   ses = (glob.glob('<depo>/sesler/<tarih>/*.mp3') or [None])[0]   # varsa seslendirme
   r = F.uret(gun, '<depo>/gonderiler/<tarih>', f'{tarih}_{gun["slug"]}', ses=ses)
   # r['video'] -> mp4, r['cover'] -> kapak jpg
   ```
   Render 1–2 dakika sürer.

   **Çizgi film günleri (`gun.cizgi_film` = true).** Video `cizgi/` klasöründeki ayrı motorla önceden çizilmiştir ve
   hazır mp4 + kapak depodadır. `F.uret` ve `F.kontrol` ÇALIŞTIRMA (eski tarz kare üretir); mp4'ten ffmpeg ile birkaç kare alıp bak, aynen yayınla.

   **Seslendirme (ElevenLabs).** Tüm Reels'ler **Fatih Yıldırım - Deep, Clear and Rich** sesiyle
   (`voice_id 7VqWGAWwo2HMrylfKrcm`, model `eleven_v4`) seslendirilir; ton sakin, güven veren usta.
   Metin `gun['seslendirme']`'dedir: her video bölümü için bir cümle grubu, aralarında `[pause]`
   (bölüm sayısı = `len(F.nominal_segmentler(veri, format))`; reels 5, mit/rakam/vitrin 4, tahmin/hizmet 3).
   Seslendirme varsa video bölümleri sese göre uzar (genelde 18–26 sn), yazılar cümlelerle aynı anda gelir.
   Bu bulut ortamı ElevenLabs dosya sunucusuna erişemediği için sesler önceden, kullanıcıyla birlikte
   üretilip `sesler/<tarih>/` altına konur. Bugün için ses dosyası yoksa videoyu sessiz üret, yayınla ve
   raporda "seslendirme yok" diye belirt (ElevenLabs'te kendin ses üretmeye çalışma — kredi harcar ve dosyayı alamazsın).
6. **Kontrol et.** `F.kontrol(gun, '/tmp/kontrol', slug)` formatın kritik anlarını (`F.KONTROL[format]`) JPEG olarak verir; hepsine Read ile bak. Yazı taşması, üst üste binme, boş sahne olmamalı. Sorun varsa metni kısaltıp yeniden üret; düzelemiyorsa yayınlama, raporla. Kontrol karelerini commit etme.
7. **Commit + push** (sadece `.mp4` ve `_kapak.jpg`; mesaj `<tarih> <slug>`).
8. **Herkese açık adres.**
   - `YAYIN_TABANI` = `https://sefatosun.github.io/fethiyeaku-instagram` (GitHub Pages). `curl -sI <taban>/gonderiler/<tarih>/<dosya>.mp4` 200 ve `video/mp4` dönmeli; Pages yayını push'tan sonra 1–3 dakika sürebilir, en fazla ~5 dakika bekle.
   - Pages 404 veriyorsa yedek: `https://raw.githubusercontent.com/sefatosun/fethiyeaku-instagram/main/<yol>`.
9. **Yayınla** (Windsor `execute_action`, connector `instagram`, account `17841437637328807`):
   - `create_video_post`: `video_url` = mp4 adresi, `caption` = günün caption'ı, `cover_url` = kapak jpg adresi, `share_to_feed` = true.
   - `create_story`: `video_url` = aynı mp4.
   - **Hata olursa bekleyip tekrar dene.** Instagram'ın medya indirme/işleme tarafı zaman zaman geçici olarak
     arıza verir ve "An unknown error has occurred" / "Unexpected response from the Instagram API" döner.
     Bu, dosya ya da adres bozuk demek DEĞİLDİR: 14 Aralık 2026'da aynı dosya 08:53–08:55 arası dört kez
     reddedildi, 13:35'te ilk denemede yayınlandı. Bu yüzden hemen pes etme, şu pencereyi uygula:
     1. deneme başarısızsa **5 dakika bekle**, aynı adresle tekrar dene.
     2. yine olmazsa **10 dakika daha bekle**, bir kez daha dene (toplam ~20 dakikalık pencere, 3 deneme).
     Beklerken video üretme ya da adres değiştirme; sorun karşı tarafta.
   - Üç deneme de başarısızsa yedek adresi (`raw.githubusercontent.com`) bir kez dene, sonra dur ve raporla.
   - `create_video_post` ve `create_story` ayrı ayrı denenir: biri başarısızsa diğerini yine de dene.
   - **Aynı videoyu iki kez yayınlama.** Her denemeden önce, önceki denemenin aslında başarılı olup olmadığını
     Windsor `get_action_history` ile doğrula (connector `instagram`, account `17841437637328807`); orada
     `succeeded: true` görünen bir `create_video_post` varsa tekrar yayınlama.
10. **Tahmin günü cevabı.** Dün `format` = `tahmin` ise: Windsor `get_data` ile dünkü gönderinin `media_id`'sini bul, `create_comment` ile
    `"✅ Doğru cevap: {veri.cevap}! {veri.cevap_aciklama} Bilenleri tebrik ederiz 👏"` yaz. Bunu bugünkü yayından sonra yap.
11. **Raporla** (Türkçe, kısa): konu, Reels ve hikaye yayınlandı mı (media id), hata varsa ne. Kapak JPEG'ini SendUserFile ile ekle.

## Formatlar ve haftalık ritim

Her format 15 sn'lik 1080x1920 videodur (sağ üstte format rozeti, sol üstte logo, üstte ilerleme çubuğu).
Yazılar sığmazsa motor otomatik küçültür, yine de metinleri kısa tut.

| Gün | format | Kurgu | `veri` alanları |
|---|---|---|---|
| Pzt | `mit` | İddia → MİT/GERÇEK damgası → neden → kapanış | iddia, hukum (MİT/GERÇEK), aciklama_baslik, detay_baslik, aciklama, kanca_sahne, hukum_sahne, aciklama_sahne |
| Sal | `reels` | Kanca → 3 adım → kapanış | kanca, kanca2, kanca_sahne, adimlar [[baslik, metin, sahne] ×3] |
| Çar | `reels` | (bilgi/püf noktası) | aynı |
| Per | `vitrin` | Kanca → ürün + marka + etiketler → kimin için → kapanış | kanca, kanca2, kanca_sahne, ust, ad, alt, chips[≤3], marka_logo, urun, neden_baslik, neden, neden_sahne |
| Cum | `tahmin` | Soru → A/B kartları → 3-2-1 → "cevabını yorumlara yaz" | soru, soru_kisa, a{sahne\|gorsel\|metin, etiket}, b{…}, ipucu, kanca_sahne, **cevap, cevap_aciklama** |
| Cmt | `rakam` | Kanca → dev rakam sayarak gelir → anlamı → kapanış | kanca, kanca2, on, sayi, ondalik, birim, etiket, rakam_sahne, detay_baslik, aciklama, aciklama_sahne |
| Paz | `hizmet` | Kanca → tik'lenen kontrol listesi → kapanış | kanca, kanca2, kanca_sahne, baslik, maddeler[≤5], liste_sahne |

Hepsinde ortak: `tema`, `son` (kapanış cümlesi, `<o>…</o>` turuncu/vurgu), `son_sahne`, isteğe bağlı `rozet` (sağ üst yazı).

**Tema** (`veri.tema`): `TEMALAR` içinden (gece, gunbatimi, nane, turuncu, mor, bordo, gokyuzu, krem). Ardışık iki gün aynı tema olmaz.

**Sahneler** (`sahneler.SAHNE`): kis_gece, aku_soguk, motor_zorlaniyor, yaz_sicak, usta_aku, takviye, multimetre, tekne_marin,
karavan, uzun_park, kisa_yol, start_stop, korozyon, sarj_cihazi, yagmur_silecek, motosiklet, aku_ic, far_acik, gosterge_isik,
yilbasi, soru_aku, kontrol_listesi, dukkan. Bir videoda aynı sahneyi en fazla iki kez kullan; ardışık günlerde aynı kanca sahnesi olmaz;
kapanışlarda dükkan / usta_aku / konuya uygun sahne dönüşümlü kullanılır. Yeni sahne gerekiyorsa `sahneler.py`'ye aynı tarzda
(renkli gradyan, gölge, viewBox 600x480) ekle ve commit et.

**Gerçek ürün fotoğrafları:** `assets/site/` (fethiyeaku.com'dan alınan Bosch, Varta, Procharge, Lexron fotoğrafları).
Sahne yerine şöyle kullanılır: `foto:site/dosya.jpg` (beyaz kart içinde tek fotoğraf) ya da
`urunler:site/a.jpg,site/b.jpg,site/c.jpg` (yan yana ürün kartları). Vitrinde `urun` alanı `.jpg` ise ürün beyaz kartta gösterilir.
Kullanıcının sohbete yüklediği yeni fotoğraflar da `assets/site/` altına eklenir.

**Ürün görselleri:** vitrinde ürün adı ve etiketler görseldeki ürünle birebir uyumlu olmalı (ör. `urun-orbus-aku.png` 12V 24Ah
elektrikli motor/bisiklet aküsüdür, binek akü değildir). Görseli Read ile açıp kontrol etmeden ürün iddiası yazma.

## İçerik kuralları (değişmez)

- Türkçe, samimi, merak uyandıran. Caption'ın **ilk satırı kanca** (soru ya da şaşırtan bir cümle), **son cümlesi soru** (yorum getirsin).
- **Fiyat, indirim, kampanya, stok iddiası yazma.**
- Doğrulanmamış teknik iddia yazma; rakamlarda yaygın kabul görmüş, güvenli değerler kullan.
- Rakip marka kötüleme yok.
- Caption sonunda **en fazla 5 hashtag**, hepsi en sonda. Her caption'da `📍 Fethiye ☎️ 0850 259 00 48`.
- Video metinleri kısa: kanca satırları ≤ 20 karakter, adım başlığı ≤ 24, açıklama ≤ 110.
- Marka ilişkileri: Bosch **bölge bayii**, Varta **satış noktası**, Orbus **yetkili satış noktası**, Lexron **satış noktası**, Procharge **Fethiye Akü'nün kendi markası (2 yıl garanti)**.
- Hizmetler: ücretsiz akü testi, yerinde akü değişimi (Fethiye ve çevresi), hafıza koruyucu ile değişim, hurda akü değerinde alınır, pazar günleri açık.

## Özel günler

Normal içerik yerine kısa, sade bir kutlama/anma videosu (satış cümlesi yok, hashtag ≤ 3): 18 Mart (anma), 23 Nisan, 1 Mayıs, 19 Mayıs, 15 Temmuz (anma), 30 Ağustos, 29 Ekim, 10 Kasım (anma: "kutlu olsun" deme; sade, `krem` ya da `gece` tema). Ramazan ve Kurban Bayramı tarihlerini web aramasıyla doğrula.

## Liste bitince

1. Son 30 günün `media_caption`'larını oku; konu tekrarlama.
2. Haftalık ritme göre o günün formatını seç, mevsime uygun konu yaz. Fikir havuzu: `konular.json` (v1) konuları, ürünler (assets/urun-*), hizmetler, marin/karavan/elektrikli motor, inverter, takviye ekipmanı.
3. Haftada en fazla 2 ürün odaklı gün; ardışık iki gün aynı marka olmaz.
4. Yazdığın günü `takvim.json` → `gunler` sonuna ekle, commit et.

## Yedek yayın görevi

Sabahki görevin yanında, her gün **10:31**'de çalışan bir yedek zamanlanmış görev vardır:
"Fethiye Akü yedek yayın kontrolü". Görevi tek: bugün yayın çıkmış mı diye bakmak, çıkmışsa
hiçbir şey yapmamak, çıkmamışsa o günün hazır videosunu yayınlamak.

Sabahki görev yayını başarıyla yaptıysa yedek görev sessizce biter. Bu yüzden sabahki görevin
"yayınlayamadım" diye bitirmesi artık günü kaybettirmez. Her iki görev de yayından önce
`get_action_history` ile bugün başarılı bir `create_video_post` olup olmadığını doğrular;
çift yayını önleyen tek koruma budur.
