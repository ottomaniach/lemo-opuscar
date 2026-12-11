# Türkçe ekleri (ottomaniach fork'u)

Bu klasör kütüphaneye Türkçe filmler için eklenenleri tutar. Orijinal `core/` ve `styles/` dokunulmadan kalır.

## Tek çizgili Türkçe font: Relief SingleLine

- `fonts/ReliefSingleLine.json` — Whiteboard Explainer (ve tek çizgili el yazısı kullanan diğer stiller) motorunun okuduğu biçimde font: `{meta, glyphs:{harf:{w, s:[[x,y,...],...]}}}`, y yukarı, 1/1000 em. 423 karakter; **ğ Ğ ş Ş ı İ ç Ç ö Ö ü Ü** dahil.
- Kaynak: [isdat-type/Relief-SingleLine](https://github.com/isdat-type/Relief-SingleLine), SIL Open Font License 1.1 (`fonts/OFL-ReliefSingleLine.txt`). Ticari kullanım serbest.
- Demonun `EMSTech.json` fontunda ğ, ş, ı, İ yok; Türkçe yazılan her filmde bunun yerine bu font kullanılır.

## Araçlar

- `relief2json.py FONT.svg ÇIKTI.json` — Relief'in SVG font dosyasını motor biçimine çevirir (eğrileri ~8 birimde bir nokta olacak şekilde örnekler).
- `preview_font.py FONT.json ÇIKTI.png "satır 1" "satır 2" ...` — fontu tahtada marker çizgisiyle önizler. Gerekli: `pip install svgpathtools cairocffi`.
- `font_deneme.png` — örnek önizleme.

## Türkçe seslendirme

Hazır TTS araçları İngilizce (Kokoro) ve Çince (edge-tts) içindir. Türkçe için:
1. Kendi kaydı (tercih edilen), ya da
2. `core/tts/tts_zh.py` ile aynı yoldan edge-tts'in Türkçe sesleri: `tr-TR-EmelNeural`, `tr-TR-AhmetNeural`. Araç film klasörüne kopyalanıp ses adı değiştirilerek kullanılır.
