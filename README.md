# Samuray Japonya'sında Bir Ronin Olsaydın? — Zaman Kırığı

"Zaman Kırığı" kanalının formatında (krem rengi yıl, kırmızı kurdele, karakter etiketleri, ikiye bölünmüş
"kırık" ekran, büyük kafalı 2D karakterler) **tamamen kodla** üretilmiş ~10 dakikalık belgesel video.

Görüntü, seslendirme, müzik ve efektlerin hiçbiri hazır dosya değildir; hepsi bu depodaki Python kodu
tarafından üretilir. ElevenLabs veya başka bir ücretli servis kullanılmaz.

## Çıktılar (`output/`)

| Dosya | Açıklama |
|---|---|
| `samuray_japonyasinda_bir_ronin_olsaydin.mp4` | 1920×1080, 30 fps, H.264 + AAC (git'e eklenmez, `build.py` üretir) |
| `kucuk_resim.png` | 1280×720 YouTube küçük resmi |
| `altyazi_tr.srt` | Türkçe altyazı (YouTube'a yüklenebilir) |
| `youtube_aciklama.txt` | Başlık, bölüm zaman damgalı açıklama ve etiketler |

## Reels / Shorts sürümü (1 dk, dikey)

`python src/reel.py` → `output/ronin_reels_1dk.mp4` (1080×1920, ~55 sn) ve `output/reels_kapak.png`.
Kendi kısa senaryosu (`REEL` listesi), dikey sahneleri ve kelime kelime vurgulanan büyük altyazıları
`src/reel.py` içindedir. Kontrol kareleri için: `python src/reel.py --stills`.

## Nasıl üretilir

```bash
pip install -r requirements.txt     # pycairo, numpy, scipy, piper-tts
sudo apt-get install ffmpeg         # yoksa
python build.py                     # her şeyi baştan üretir (~15-25 dk, 4 çekirdek)
python build.py --skip-render       # sadece ses/miks değiştiyse görüntüyü yeniden çizmez
```

İlk çalıştırmada Türkçe Piper ses modeli (`tr_TR-fahrettin-medium`, ~63 MB) GitHub'dan otomatik indirilir.

## Yapı

```
build.py            tek komutla tüm üretim hattı
src/script.py       senaryo: sahneler, anlatım metni, müzik ruh hali, ortam sesi, efekt zamanları
src/tts.py          Piper ile yerel Türkçe seslendirme + zaman çizelgesi (build/timeline.json)
src/audio.py        sentezlenmiş müzik (koto, shakuhachi, shamisen, taiko, drone), ortam sesleri,
                    efektler (kılıç, gong, çan...), ducking ve mastering → build/mix.wav
src/core.py         çizim çekirdeği: yazı, kurdele, etiket, kamera, geçişler, gren/vinyet
src/chars.py        kanal stilinde karakterler (ronin, şogun, daimyo, köylü, Musashi, 47 ronin...)
src/bgs.py          arka planlar: Fuji, kale, evler, torii, çam/sakura, deniz, yağmur/kar, Japonya haritası
src/scenes1.py      giriş → Bölüm 3 sahneleri
src/scenes2.py      Bölüm 4 → kapanış sahneleri
src/render.py       paralel kare çizimi + ffmpeg kodlama
src/extras.py       küçük resim, SRT, YouTube açıklaması
assets/fonts/       Luckiest Guy, Paytone One, Yuji Boku (OFL / Apache lisanslı Google Fonts)
assets/data/        Japonya kıyı çizgisi (Natural Earth, world-atlas paketi)
```

## Düzenleme ipuçları

* **Metni değiştirmek:** `src/script.py` içindeki satırları düzenle, `python build.py` çalıştır.
  Sahne süreleri seslendirmeye göre otomatik ayarlanır; ekrandaki etiketler kelime zamanlarına bağlıdır.
* **Telaffuz:** `PRONOUNCE` listesine "ekrandaki yazım → okunuş" çifti ekle (ör. `("Musashi", "Musaşi")`).
* **Tek sahneyi kontrol etmek:** `python src/render.py --stills musashi duel` → `build/stills/*.png`
* **Belirli saniyeden kare:** `python src/render.py --at 12.5 300`

## Tarihsel notlar

Senaryodaki bilgiler genel kabul gören kaynaklara dayanır: Sekigahara (1600) sonrası toprak
müsadereleri, Tokugawa Ieyasu'nun 1603'te şogun olması, koku sistemi (1 koku ≈ 150 kg pirinç),
Musashi–Kojiro düellosu (1612, efsanevi ayrıntılar "efsaneye göre" diye belirtilmiştir),
Osaka Kuşatması (1614–1615), Keian Olayı (1651) ve ardından gevşetilen evlat edinme kuralları,
Ako Olayı / 47 Ronin (1701–1703; 46'sına seppuku cezası verildi) ve Sengakuji tapınağındaki mezarlar.
