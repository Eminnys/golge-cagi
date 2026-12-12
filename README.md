# Gölge Çağı: Çanta Savaşları

Orta Çağ temalı, çanta düzenlemeli otomatik savaş oyunu (Backpack Battles tarzı).
Irkını seç, tüccardan eşya al, çantana yerleştir, yoldaşlarını büyüt ve savaşları izle.

**Oyna:** https://eminnys.github.io/golge-cagi/

## Özellikler
- 5 ırk: İnsan, Elf, Cüce, Ork, Kurtadam — her birinin sınıfları ve nihai yetenekleri
- Sefer modu (3 bölüm, dallanan harita, boss'lar), Dereceli lig modu, Sonsuz mod, Günlük Sefer
- 10 evcil yoldaş (yavru → genç → yetişkin), besleme ve büyüme
- Eşya setleri, birleştirme (+), runlar, Kader Sunağı, olaylar ve görevler
- Telefonda uygulama gibi kurulabilir (PWA)

## Klasörler
| Klasör | İçerik |
|---|---|
| `index.html` | Oyunun tamamı (HTML + CSS + JS tek dosyada) |
| `assets/` | Görseller, müzik ve ses efektleri |
| `tools/art/` | Görsel kesme/işleme betikleri (kolajdan eşya, sprite sheet vb.) |
| `tools/test/` | Oyun botu, denge simülasyonu ve regresyon testleri |

## Yerelde çalıştırma
```
python3 -m http.server 8765
```
Sonra tarayıcıda `http://localhost:8765` adresini aç.
