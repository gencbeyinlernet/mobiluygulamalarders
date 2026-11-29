# Mobil Uygulamalar Dersi

Java ve Android Studio ile Android uygulama geliştirme: eğitmen rehberi formatında ders planları.

- Site: https://gencbeyinlernet.github.io/mobiluygulamalarders/
- Dersler: `dersler/ders-01.html` … `ders-26.html`
- Ortak stil ve betik: `assets/`

## Yeni ders ekleme

Ders 9 ve sonrası `tools/dersler/dNN.py` veri dosyalarından üretilir:

```bash
TOPLAM_DERS=26 python3 tools/ders_uret.py tools/dersler/d*.py
python3 tools/index_uret.py
```
