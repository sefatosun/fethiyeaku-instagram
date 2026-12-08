# Fethiye Akü — Günlük Instagram Görevi Kılavuzu

Bu dosya, her sabah 08:45'te (Europe/Istanbul) çalışan görevin talimatıdır.
Görev sıfırdan başlayan bir oturumda çalışır; bu dosya dışında hiçbir şey hatırlamaz.

## Depo düzeni

```
brandkit.py      üretim motoru (Post, ICON, post_from_dict, render_jpeg)
fontcss.txt      gömülü Barlow / Barlow Condensed fontları
konular.json     konu takvimi + özel gün içerikleri
assets/          logolar ve ürün görselleri (kesilmiş, saydam PNG)
gonderiler/      yayınlanan görseller: gonderiler/YYYY-MM-DD/*.jpg
KILAVUZ.md       bu dosya
```

Instagram hesabı: **fethiyeaku** — Windsor.ai hesap id `17841437637328807`, connector `instagram`.

## Her sabahki adımlar

1. **Depoyu hazırla.** `sefatosun/fethiyeaku-instagram` deposunu push erişimiyle oturuma ekle (add_repo, access "push"), verilen komutla klonla. Chromium ve Playwright hazırdır; `playwright install` çalıştırma. PIL yoksa `pip install pillow --break-system-packages`.
2. **Bugünü belirle.** Tarihi saat aracından al (Europe/Istanbul).
3. **Bugün zaten paylaşıldı mı?** Windsor `get_fields` → `get_data` ile `instagram` connector'ından son 3 günün `timestamp`, `media_caption` alanlarını oku. Bugün tarihli bir feed gönderisi (IMAGE/CAROUSEL_ALBUM/REELS) zaten varsa hiçbir şey yayınlama, sadece "bugün zaten paylaşılmış" diye raporla ve bitir.
4. **Konuyu seç.**
   - `konular.json` → `ozel_gunler` içinde bugünün tarihi varsa o özel günün içeriğini (`ozel_gun_icerik`) kullan. Listede o güne denk gelen `_ozel_gun` yer tutucusu atlanır.
   - Yoksa: `index = (bugün − baslangic).gün`. `index` negatifse hiçbir şey yayınlama. `gonderiler[index]` varsa onu kullan (negatif indeksle listenin sonundan okuma yapma).
   - Liste bittiyse: aşağıdaki **"Liste bitince"** bölümüne göre yeni bir konu yaz.
5. **Üret.**
   ```python
   import sys, json; sys.path.insert(0, '<depo yolu>')
   from brandkit import post_from_dict, render_jpeg
   r = render_jpeg(post_from_dict(g['post']), f'{tarih}_{g["slug"]}', '<depo>/gonderiler/<tarih>')
   ```
   `render_jpeg` 4x5 ve 9x16 JPEG üretir (yanında HTML/PNG de çıkar; HTML ve PNG'leri sil, sadece `.jpg` commit edilir).
6. **Kontrol et.** İki JPEG'i Read ile aç ve bak: yazı taşması, üst üste binme, yanlış logo, kesik ürün olmamalı. Sorun varsa metni kısaltıp yeniden üret. Düzelemiyorsa yayınlama, raporla.
7. **Yayına hazırla.** `gonderiler/<tarih>/` klasörünü commit et ve push et (mesaj: `<tarih> <slug>`).
   Görsel adresi:
   `https://raw.githubusercontent.com/sefatosun/fethiyeaku-instagram/main/gonderiler/<tarih>/<dosya>.jpg`
   Adres 200 dönene kadar (en fazla ~2 dakika) `curl -sI` ile bekle.
8. **Yayınla (Windsor `execute_action`, connector `instagram`, account `17841437637328807`).**
   - `create_image_post`: `image_url` = 4x5 JPEG, `caption` = gönderinin caption'ı, `alt_text` = kısa Türkçe görsel açıklaması.
   - `create_story`: `image_url` = 9x16 JPEG (hikayede caption yoktur).
   - Bir eylem hata verirse bir kez tekrar dene; yine olmazsa diğerini yine de dene ve hatayı raporla. Aynı gönderiyi iki kez yayınlama.
9. **Raporla.** Kısa Türkçe özet: konu, gönderi + hikaye yayınlandı mı, hata varsa ne. Görsellerin JPEG'lerini SendUserFile ile ekle.

## İçerik kuralları (değişmez)

- Dil Türkçe, ton samimi ve bilgilendirici; satış baskısı yok.
- **Fiyat, indirim, kampanya, stok iddiası yazma.** Bunlar onaysız yayınlanmaz.
- Doğrulanmamış teknik iddia yazma. Rakam kullanacaksan yaygın kabul görmüş ve güvenli olanı yaz (ör. 12,6 V tam dolu).
- Rakip marka kötüleme yok.
- Caption sonunda **en fazla 5 hashtag**, hepsi en sonda.
- Her caption'da: `📍 Fethiye ☎️ 0850 259 00 48`.
- Marka ilişkileri: Bosch **bölge bayii**, Varta **satış noktası**, Orbus **yetkili satış noktası**, Lexron **satış noktası**, Procharge **Fethiye Akü'nün kendi markası (2 yıl garanti)**.
- Hizmetler: ücretsiz akü testi, yerinde akü değişimi (Fethiye ve çevresi), hafıza koruyucu ile değişim, hurda akü değerinde alınır, pazar günleri açık.

## Tasarım kuralları

- Lacivert zemin, turuncu vurgu `#F2892F`, Barlow / Barlow Condensed — hepsi `brandkit.py` içinde, değiştirme.
- Başlık iki satır: `h1` beyaz, `h2` turuncu. Her satır kısa olmalı (9:16'da ~16, 4:5'te ~18 karakteri geçmesin).
- `sub` içinde `<o>|</o>` turuncu ayraçtır.
- Tedarikçi logosu `dealer` ile üstte ortalanır; `badge` sağ üstte kısa kelime (en fazla ~7 harf).
- Bir gönderide `rows` (numaralı liste, en fazla 5) **veya** `hero` (ürün görseli) kullan; ikisini birlikte kullanma.
- Ürün görselleri: `urun-bosch-s5a08.png`, `urun-bosch-s5a.png`, `urun-varta-n70-efb.png`, `urun-procharge-aku.png`, `urun-procharge-efb70.png`, `urun-orbus-aku.png`, `urun-apec-motor.png`, `urun-lexron-inverter.png`, `urun-jumpstarter.png`, `urun-takviye-kablo.png`, `urun-bosch-silecek.png`.
- Logolar: `logo-bosch.png`, `logo-varta-clarios.png`, `logo-procharge.png`, `logo-orbus.png`, `logo-lexron.png`.
- İkonlar (`feats` için): gauge, clock, pin, tools, cycle, shield, battery, copper, section, sine, blade, clip, startstop, calendar, bolt, steps, sun, snow, rain, phone.

## Özel günler

`konular.json` → `ozel_gunler` dışındaki şu günlerde normal konu yerine kısa bir kutlama/anma gönderisi yap (`hero` ve ürün yok; `kicker` + `h1/h2` + `sub`):
18 Mart (anma), 23 Nisan, 1 Mayıs, 19 Mayıs, 15 Temmuz (anma), 30 Ağustos, 29 Ekim, 10 Kasım (anma: "kutlu olsun" deme, sade ve saygılı yaz, turuncu yerine beyaz vurgu tercih et).
Ramazan ve Kurban Bayramı tarihlerini o yıl için web aramasıyla doğrula; tahmin etme.
Özel gün gönderisinde satış cümlesi yazma; hashtag en fazla 3.

## Liste bitince

`gonderiler` listesi bittiğinde yeni konu sen yazarsın:
1. Son 30 günün `media_caption`'larını Windsor'dan oku; aynı konuyu tekrarlama.
2. Mevsime uygun bir konu seç. Sütunlar (dönüşümlü kullan): bilgilendirme (akü bakımı, arıza belirtileri, doğru kullanım) · ürün tanıtımı (yukarıdaki ürün görselleri) · hizmet (test, yerinde değişim, pazar açık) · marin/karavan/elektrikli motor · inverter ve takviye ekipmanı.
3. Haftada en fazla 2 ürün tanıtımı; ardışık iki gün aynı marka olmasın.
4. `konular.json` biçiminde `post` + `caption` yaz, kurallara uy, üret, kontrol et, yayınla.
5. Yazdığın yeni konuyu `konular.json` → `gonderiler` listesinin sonuna ekle ve commit et, böylece geçmiş kayıt altında kalır.
