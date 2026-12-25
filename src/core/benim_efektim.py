# ADIM 5 — kendi efektin. Tek kural: kare alır, AYNI BOYUTTA kare döndürür (uint8).
# t = program başlayalı geçen saniye; zamanla değişen efektler için.
from __future__ import annotations

import numpy as np


def popart(kare: np.ndarray, t: float) -> np.ndarray:
    """Örnek: kareyi küçült, dört köşeye farklı renk sırasıyla koy."""
    k = kare[::2, ::2]
    ust = np.hstack([k, 255 - k])
    alt = np.hstack([k[:, :, [1, 2, 0]], k[:, :, [2, 0, 1]]])
    return np.vstack([ust, alt])[:kare.shape[0], :kare.shape[1]]


# def efektim(kare: np.ndarray, t: float) -> np.ndarray:
#     sonuc = kare.copy()
#     ...
#     return sonuc


# Yeni efektini yazınca buraya ekle: "isim": fonksiyon
def dalga(kare: np.ndarray, t: float) -> np.ndarray:
    """Her satırı zamana bağlı sinüs dalgasıyla yatay kaydırır."""
    sonuc = kare.copy()
    for y in range(kare.shape[0]):
        kayma = int(15 * np.sin(y / 25 + 4 * t))
        sonuc[y] = np.roll(kare[y], kayma, axis=0)
    return sonuc

EFEKTLER = {"Pop-art": popart, "Dalga": dalga}
