# Fethiye Akü — Günlük Instagram Görevi Kılavuzu (v4: çizgi film Reels + Hikaye)

Bu dosya her sabah 08:45'te (Europe/Istanbul) çalışan görevin talimatıdır.
Görev sıfırdan başlayan bir oturumda çalışır; bu dosya dışında hiçbir şey hatırlamaz.

**Kural: Her gün en fazla bir hazır çizgi film yayınlanır; aynı video hem Reels (feed'de de görünür) hem hikaye olarak yayınlanır.**

## Depo düzeni

```
formatlar.py     ESKİ motor (emekli, kullanma)
sahneler.py      renkli illüstrasyon kütüphanesi: SAHNE['ad']()
brandkit.py      eski statik kart motoru (artık kullanılmıyor; 'cizim' formatı 'reels' olarak işlenir)
fontcss.txt      gömülü Barlow / Barlow Condensed
takvim.json      günlük takvim (v4) — ESAS KAYNAK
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
   - Liste bittiyse hiçbir şey yayınlama; "takvim bitti" diye raporla.
5. **Hazır videoyu al. ÜRETME.** `gun.durum` = `bos` ise ya da `gonderiler/<tarih>/<tarih>_<slug>.mp4` yoksa bugün hiçbir şey yayınlama;
   "bugün için hazır çizgi film yok" diye raporla ve bitir. Eski motor (`formatlar.py`, `F.uret`) 26 Aralık 2026'da Sefa'nın isteğiyle
   emekli edildi: eski tarz video ÜRETME, YAYINLAMA. Takvime kendin gün ekleme.
6. **Kontrol et.** mp4'ten ffmpeg ile 5-6 kare alıp Read ile bak (yazı taşması, boş sahne). Sorun varsa yayınlama, raporla.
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
10. (Kaldırıldı: soru-cevap videoları 26 Aralık 2026'da bırakıldı, cevap yorumu yazılmaz.)
11. **Raporla** (Türkçe, kısa): konu, Reels ve hikaye yayınlandı mı (media id), hata varsa ne. Kapak JPEG'ini SendUserFile ile ekle.

## İçerik rotası

Haftalık ritim, seri isimleri, konu havuzu ve özel günler: `ROTA.md`. Çizgi film motoru: `cizgi/`.
Performans notları: `analiz.md`.

## İçerik kuralları (değişmez)

- Türkçe, samimi, merak uyandıran. Caption'ın **ilk satırı kanca** (soru ya da şaşırtan bir cümle), **son cümlesi soru** (yorum getirsin).
- **Fiyat, indirim, kampanya, stok iddiası yazma.**
- Doğrulanmamış teknik iddia yazma; rakamlarda yaygın kabul görmüş, güvenli değerler kullan.
- Rakip marka kötüleme yok.
- Fethiye Akü / Oto Önder tamirci değildir: tamirhane sahnesi ya da "oto tamir" yazısı kullanma (yedek parça ve akü satışı, akü testi ve değişimi).
- Soru-cevap / tahmin (A mı B mi) formatı yapma.
- Caption sonunda **en fazla 5 hashtag**, hepsi en sonda. Her caption'da `📍 Fethiye ☎️ 0850 259 00 48`.
- Video metinleri kısa: kanca satırları ≤ 20 karakter, adım başlığı ≤ 24, açıklama ≤ 110.
- Marka ilişkileri: Bosch **bölge bayii**, Varta **satış noktası**, Orbus **yetkili satış noktası**, Lexron **satış noktası**, Procharge **Fethiye Akü'nün kendi markası (2 yıl garanti)**.
- Hizmetler: ücretsiz akü testi, yerinde akü değişimi (Fethiye ve çevresi), hafıza koruyucu ile değişim, hurda akü değerinde alınır, pazar günleri açık.

## Özel günler

Normal içerik yerine kısa, sade bir kutlama/anma videosu (satış cümlesi yok, hashtag ≤ 3): 18 Mart (anma), 23 Nisan, 1 Mayıs, 19 Mayıs, 15 Temmuz (anma), 30 Ağustos, 29 Ekim, 10 Kasım (anma: "kutlu olsun" deme; sade, `krem` ya da `gece` tema). Ramazan ve Kurban Bayramı tarihlerini web aramasıyla doğrula.

## Yedek yayın görevi

Sabahki görevin yanında, her gün **10:31**'de çalışan bir yedek zamanlanmış görev vardır:
"Fethiye Akü yedek yayın kontrolü". Görevi tek: bugün yayın çıkmış mı diye bakmak, çıkmışsa
hiçbir şey yapmamak, çıkmamışsa o günün hazır videosunu yayınlamak.

Sabahki görev yayını başarıyla yaptıysa yedek görev sessizce biter. Bu yüzden sabahki görevin
"yayınlayamadım" diye bitirmesi artık günü kaybettirmez. Her iki görev de yayından önce
`get_action_history` ile bugün başarılı bir `create_video_post` olup olmadığını doğrular;
çift yayını önleyen tek koruma budur.
