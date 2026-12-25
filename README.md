# Canlı Kamera Atölyesi
Python, OpenCV, NumPy ve Pillow ile canlı görüntü işleme.

## Kurulum
`python -m pip install -r gereksinimler.txt`

## Kullanım
- `python adim1_kamera.py`: kamera
- `python adim2_filtreler.py`: 0–5 ile filtre seçimi
- `python adim3_hareket.py`: hareket algılama
- `python adim4_pelerin.py`: r ile renk seç, b ile arka plan al
- `python adim5_efektim.py`: boşluk ile Pop-art ve Dalga arasında geçiş
- q ile çıkış. Kamera yoksa KAYNAK değerini `"ornek/oda.mp4"` yapın.
- `python kontrol.py`: otomatik kontroller.

Dalga efekti, her görüntü satırını zamana bağlı sinüs fonksiyonuyla yatay kaydırır.
