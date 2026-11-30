import os
import cv2
import numpy as np
from skimage.feature import local_binary_pattern

# Görev 2: LBP (Local Binary Patterns) özniteliklerinin çıkarılması ve görselleştirilmesi

klasor_yolu = os.path.dirname(os.path.abspath(__file__))
resim = cv2.imread(os.path.join(klasor_yolu, 'resim.jpg'), cv2.IMREAD_GRAYSCALE)


def lbp_manuel(gri):
    # Her pikselin 8 komşusu merkezle karşılaştırılır: komşu >= merkez ise 1, değilse 0.
    # 8 bit saat yönünde birleştirilip 0-255 arası bir LBP kodu elde edilir.
    g = gri.astype(np.int16)
    merkez = g[1:-1, 1:-1]
    komsular = [(-1, -1), (-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1)]
    kod = np.zeros_like(merkez, dtype=np.uint8)
    for bit, (dy, dx) in enumerate(komsular):
        komsu = g[1 + dy:g.shape[0] - 1 + dy, 1 + dx:g.shape[1] - 1 + dx]
        kod |= ((komsu >= merkez).astype(np.uint8) << (7 - bit))
    return np.pad(kod, 1)


# 1) Kendi yazdığımız klasik 3x3 LBP
lbp_klasik = lbp_manuel(resim)
cv2.imwrite(os.path.join(klasor_yolu, 'gorev2_lbp_manuel.png'), lbp_klasik)

# 2) scikit-image ile dönmeden bağımsız "uniform" LBP (P=8 komşu, R=1 yarıçap)
P, R = 8, 1
lbp_uniform = local_binary_pattern(resim, P, R, method='uniform')  # değerler 0..P+1
lbp_uniform_gorsel = (lbp_uniform / lbp_uniform.max() * 255).astype(np.uint8)
cv2.imwrite(os.path.join(klasor_yolu, 'gorev2_lbp_uniform.png'), lbp_uniform_gorsel)

# Öznitelik vektörü: LBP kodlarının normalize histogramı
hist_klasik, _ = np.histogram(lbp_klasik, bins=256, range=(0, 256), density=True)
hist_uniform, _ = np.histogram(lbp_uniform, bins=P + 2, range=(0, P + 2), density=True)


def histogram_ciz(hist, genislik=640, yukseklik=300):
    tuval = np.full((yukseklik, genislik, 3), 255, np.uint8)
    cubuk = genislik / len(hist)
    olcek = (yukseklik - 20) / hist.max()
    for i, v in enumerate(hist):
        x1, x2 = int(i * cubuk), max(int((i + 1) * cubuk) - 1, int(i * cubuk) + 1)
        cv2.rectangle(tuval, (x1, yukseklik), (x2, yukseklik - int(v * olcek)), (180, 90, 30), -1)
    return tuval


cv2.imwrite(os.path.join(klasor_yolu, 'gorev2_lbp_uniform_histogram.png'), histogram_ciz(hist_uniform))

print('Klasik LBP öznitelik vektörü uzunluğu :', hist_klasik.size)
print('Uniform LBP öznitelik vektörü uzunluğu:', hist_uniform.size)
print('Uniform LBP histogramı:', np.round(hist_uniform, 3))


"""
Yorum:
- LBP resmi bir doku haritasıdır: gerçekten düz bölgeler (gökyüzü, su yüzeyi) benzer kodlar alır ve
  düzgün görünür. Asfalt gibi ince taneli yüzeyler ise gözle düz görünse de piksel düzeyinde küçük
  parlaklık farkları olduğu için karlı/gürültülü bir desen oluşturur.
- Şerit çizgileri, araçlar ve direkler gibi kenarlar LBP resminde belirgin çizgiler olarak kalır.
- LBP sadece komşuların merkeze göre büyük/küçük olmasına baktığı için resmin genel parlaklığı
  artsa ya da azalsa kodlar değişmez; yani monoton aydınlatma değişimlerine dayanıklıdır.
- "Uniform" yöntemde sadece en fazla 2 adet 0-1 geçişi olan desenler ayrı tutulur (kenar, köşe,
  nokta gibi), geri kalanlar tek bir kutuda toplanır. Böylece 256 yerine P+2 = 10 boyutlu, dönmeden
  bağımsız ve daha kısa bir öznitelik vektörü elde edilir.
"""
