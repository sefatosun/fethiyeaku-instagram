# Fethiye Akü — Günlük Instagram Görevi Kılavuzu (v2: Reels + Hikaye)

Bu dosya her sabah 08:45'te (Europe/Istanbul) çalışan görevin talimatıdır.
Görev sıfırdan başlayan bir oturumda çalışır; bu dosya dışında hiçbir şey hatırlamaz.

**Kural: Her gün tek bir Reels videosu üretilir; aynı video hem Reels (feed'de de görünür) hem hikaye olarak yayınlanır.**

## Depo düzeni

```
formatlar.py     format motoru: uret(gun, klasor, slug), reels_kare(veri, ms, jpg), TEMALAR, TEMA_SIRASI
sahneler.py      renkli illüstrasyon kütüphanesi: SAHNE['ad']()
brandkit.py      eski statik kart motoru (yalnızca 'cizim' formatı kullanır)
fontcss.txt      gömülü Barlow / Barlow Condensed
takvim.json      günlük takvim (v2) — ESAS KAYNAK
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
4. **Günü seç** (`takvim.json`):
   - `ozel_gunler` içinde bugün varsa `ozel_gun_icerik[ad]` kullanılır (yoksa "Özel günler" bölümüne göre yaz).
   - Değilse `index = (bugün − baslangic).gün`. Negatifse hiçbir şey yapma. `gunler[index]` varsa onu kullan.
   - Liste bittiyse "Liste bitince" bölümüne göre yeni gün yaz, `gunler` sonuna ekle.
5. **Üret.** `gonderiler/<tarih>/<tarih>_<slug>.mp4` zaten varsa (önceden üretilmiş) onu kullan. Yoksa:
   ```python
   import sys, json; sys.path.insert(0, '<depo>')
   import formatlar as F
   r = F.uret(gun, '<depo>/gonderiler/<tarih>', f'{tarih}_{gun["slug"]}')
   # r['video'] -> mp4, r['cover'] -> kapak jpg
   ```
   Render ~1 dakika sürer.
6. **Kontrol et.** `F.reels_kare(gun['veri'], ms, jpg)` ile 1500, 4700, 7700, 10700, 13900 ms karelerini üret ve Read ile bak. Yazı taşması, üst üste binme, boş sahne olmamalı. Sorun varsa metni kısaltıp yeniden üret; düzelemiyorsa yayınlama, raporla. Kontrol karelerini commit etme.
7. **Commit + push** (sadece `.mp4` ve `_kapak.jpg`; mesaj `<tarih> <slug>`).
8. **Herkese açık adres.**
   - `YAYIN_TABANI` = `https://sefatosun.github.io/fethiyeaku-instagram` (GitHub Pages). `curl -sI <taban>/gonderiler/<tarih>/<dosya>.mp4` 200 ve `video/mp4` dönmeli; Pages yayını push'tan sonra 1–3 dakika sürebilir, en fazla ~5 dakika bekle.
   - Pages 404 veriyorsa yedek: `https://raw.githubusercontent.com/sefatosun/fethiyeaku-instagram/main/<yol>`.
9. **Yayınla** (Windsor `execute_action`, connector `instagram`, account `17841437637328807`):
   - `create_video_post`: `video_url` = mp4 adresi, `caption` = günün caption'ı, `cover_url` = kapak jpg adresi, `share_to_feed` = true.
   - `create_story`: `video_url` = aynı mp4.
   - Hata olursa bir kez tekrar dene; olmazsa diğerini yine de dene ve raporla. Aynı videoyu iki kez yayınlama.
10. **Tahmin günü cevabı.** Dün `format` = `tahmin` ise ve `veri.cevap` varsa: Windsor `get_data` ile dünkü gönderinin `media_id`'sini bul, `create_comment` ile cevabı yaz ("Doğru cevap: B — …"). Bunu bugünkü yayından sonra yap.
11. **Raporla** (Türkçe, kısa): konu, Reels ve hikaye yayınlandı mı (media id), hata varsa ne. Kapak JPEG'ini SendUserFile ile ekle.

## Formatlar ve haftalık ritim

Her gün `format` alanı videonun kurgusunu belirler. Takvim yazılırken haftalık ritim:

| Gün | format | Kurgu |
|---|---|---|
| Pzt | `mit` | İddia → hüküm damgası (MİT/GERÇEK) → 2 açıklama → kapanış |
| Sal | `reels` | Kanca → 3 adım (her adım kendi sahnesi) → kapanış |
| Çar | `reels` | (bilgi/püf noktası) |
| Per | `vitrin` | Ürün sahneye girer, ad + etiketler, kapanış |
| Cum | `tahmin` | Soru → A/B → 3-2-1 → "cevabı yorumlara yaz"; cevap ertesi gün yorumda |
| Cmt | `rakam` | Dev rakam sayarak gelir → anlamı → kapanış |
| Paz | `reels` | Hizmet / usta / pazar açığız |

**Tema** (`veri.tema`): `TEMALAR` içinden. Ardışık iki gün aynı tema olmaz; `TEMA_SIRASI` dönüşümlü kullanılır. Konuya uygun seç (kış → gece/gokyuzu, yaz → gunbatimi, ürün → turuncu/krem).

**Sahneler** (`sahneler.SAHNE`): kis_gece, aku_soguk, motor_zorlaniyor, yaz_sicak, usta_aku, takviye, multimetre. Bir videoda aynı sahne iki kez kullanılmaz; ardışık günlerde aynı kanca sahnesi kullanılmaz. Yeni sahne gerekiyorsa `sahneler.py`'ye aynı tarzda (renkli gradyan, gölge, viewBox 600x480) ekle ve commit et.

## İçerik kuralları (değişmez)

- Türkçe, samimi, merak uyandıran. Caption'ın **ilk satırı kanca** (soru ya da şaşırtan bir cümle), **son cümlesi soru** (yorum getirsin).
- **Fiyat, indirim, kampanya, stok iddiası yazma.**
- Doğrulanmamış teknik iddia yazma; rakamlarda yaygın kabul görmüş, güvenli değerler kullan.
- Rakip marka kötüleme yok.
- Caption sonunda **en fazla 5 hashtag**, hepsi en sonda. Her caption'da `📍 Fethiye ☎️ 0850 259 00 48`.
- Video metinleri kısa: kanca satırları ≤ 18 karakter, adım başlığı ≤ 24, açıklama ≤ 70.
- Marka ilişkileri: Bosch **bölge bayii**, Varta **satış noktası**, Orbus **yetkili satış noktası**, Lexron **satış noktası**, Procharge **Fethiye Akü'nün kendi markası (2 yıl garanti)**.
- Hizmetler: ücretsiz akü testi, yerinde akü değişimi (Fethiye ve çevresi), hafıza koruyucu ile değişim, hurda akü değerinde alınır, pazar günleri açık.

## Özel günler

Normal içerik yerine kısa, sade bir kutlama/anma videosu (satış cümlesi yok, hashtag ≤ 3): 18 Mart (anma), 23 Nisan, 1 Mayıs, 19 Mayıs, 15 Temmuz (anma), 30 Ağustos, 29 Ekim, 10 Kasım (anma: "kutlu olsun" deme; sade, `krem` ya da `gece` tema). Ramazan ve Kurban Bayramı tarihlerini web aramasıyla doğrula.

## Liste bitince

1. Son 30 günün `media_caption`'larını oku; konu tekrarlama.
2. Haftalık ritme göre o günün formatını seç, mevsime uygun konu yaz. Fikir havuzu: `konular.json` (v1) konuları, ürünler (assets/urun-*), hizmetler, marin/karavan/elektrikli motor, inverter, takviye ekipmanı.
3. Haftada en fazla 2 ürün odaklı gün; ardışık iki gün aynı marka olmaz.
4. Yazdığın günü `takvim.json` → `gunler` sonuna ekle, commit et.
