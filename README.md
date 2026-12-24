# physics-studio.github.io

Siteyi yayınlayan depo (Physics.Studio, https://physicsstudio.com.tr).

- Kaynak dosyalar ZIP paketlerindedir; kökte yayınlanmayan kopya tutulmaz.
- Yayın `.github/workflows/yayinla.yml` ile yapılır: kök dizindeki ZIP'ler ada göre (ASCII sırasıyla) `_site` içine açılır, sonra `icerik/` ve `google*.html` eklenir. Aynı yola sahip dosyada sonraki ZIP kazanır.
- Değişiklikler dev dalından PR ile gelir; `main` birleştirilince site yayınlanır.
- Üst menü, `duzen.css`/`duzen.js` bağlantıları ve `arama.json` yayın sırasında `.github/duzen.py` ile eklenir; menüyü değiştirmek için bu betik düzenlenir (sayfalardaki menü HTML'i yayında ezilir).
