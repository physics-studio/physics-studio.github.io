# physics-studio.github.io

Siteyi yayınlayan depo (Physics.Studio, https://physicsstudio.com.tr).

- Sayfalar, betikler ve görseller `site/` klasöründedir; yayınlanan adres yapısı bu klasörle aynıdır. İçerik verileri (`*.json`) depo kökündeki `icerik/` klasöründedir.
- Yayın `.github/workflows/yayinla.yml` ile yapılır: `site/` kopyalanır, sonra `icerik/` ve `google*.html` eklenir.
- ZIP paketi kullanılmaz; kökte bir `.zip` varsa yayın hata verip durur (önceki yayın açık kalır).
- Değişiklikler dev dalından PR ile gelir; `main` birleştirilince site yayınlanır.
- Üst menü, `duzen.css`/`duzen.js` bağlantıları ve `arama.json` yayın sırasında `.github/duzen.py` ile eklenir; menüyü değiştirmek için bu betik düzenlenir (sayfalardaki menü HTML'i yayında ezilir).

## Yeni laboratuvar ya da simülasyon eklerken

Ortak davranışlar `duzen.js` / `duzen.css` ile gelir; sayfaya özel kod gerekmez, şu kurallar yeterli:

**Laboratuvar** (favori, ayarlarla paylaşım, "kaldığın yerden devam")
- Dosya adı `-laboratuvari.html` ile biter.
- `<main>` içinde tek bir `<h1>` vardır.
- Sekme ve seçenek düğmeleri `aria-selected` ya da `aria-pressed` taşır ve şu niteliklerden biriyle ayırt edilir: `data-g`, `data-s`, `data-n`, `data-m`, `data-tip`, `data-es`, `data-sec`, `data-deger`, `data-p`, `data-ep`. Mevcut bir laboratuvarı kalıp almak en kolayı.
- Sürgü, onay kutusu ve listelerin `id` değeri vardır.

**Simülasyon** (`izle.html` içindeki ortak yerleşim)
- Ayar kutusu `.fncontrols` ya da `.settings` sınıfını taşır; geniş ekranda sahnenin altında gösterilir, telefonda ayrıca "Ayarlar" panelinden açılır.
- Kutudaki her sürgünün/kutunun bir `<label>` metni ve `id` değeri olur. Kutuya yazı koyacaksan durum yazıları için `.fn-state` kullan; diğer düz yazılar panele taşınmaz.
- Sahne ilk `<canvas>` öğesidir; kök kapsayıcı `.container` ya da `.card` olur.
- Tuval yalnızca sahneyse yüksekliği genişliğini aşmasın (geniş ekranda ekrana sığdırılır); uzun tuval "sahne + analiz" sayılır ve geniş tutulur.

**Koyu tema** (simülasyon)
- Ek kod gerekmez: yayında `site/koyu-sim.js` eklenir ve çizim renkleri koyuya çevrilir. `class="analysis"` bölümü olan simülasyonlar kendi koyu görünümünü kullanır. Laboratuvarlara da eklenir; rengi anlam taşıyan çizimi (gölge, perde, gökyüzü…) `koyuKoru(true)`/`koyuKoru(false)` arasına alın.
- Rengi fiziksel anlam taşıyan çizimi (girişim saçağı, renk haritası gibi) `koyuKoru(true)` … `koyuKoru(false)` arasına alın: `if (window.koyuKoru) koyuKoru(true);`

