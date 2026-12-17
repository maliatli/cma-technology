# CMA Technology

Tanıtım sitesi; 11 dilde Ezangâh'ı anlatır. Türkçe kökte, diğer diller `<dil>/` klasöründedir.

- `sync.py <ezangah deposu> <ffmpeg> [namaz ekranı görüntüleri]`: mağaza metinlerini (`store/<dil>/`, `tool/store/copy.dart`)
  `content.json`'a, ekran görüntülerini `img/<dil>/` altına alır. YouTube'da olmayan videolar (şimdilik Özbekçe) siteden sunulur.
- `python3 build.py`: sayfaları yazar. Sitenin kendi metinleri `build.py` içindeki `U` sözlüğündedir.
- Videolar ziyaretçi oynat'a basınca youtube-nocookie.com'dan yüklenir.

Logo ve simgeler (`logo.svg`, `icon.svg`, `favicon.ico`, `apple-touch-icon.png`) CMA logo paketinden gelir.
Yazı tipi Space Grotesk (SIL Open Font License 1.1).
`google66cccfd007f0caf2.html` Google Search Console sahiplik dosyasıdır, silinmez.
