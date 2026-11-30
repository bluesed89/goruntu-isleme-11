import os
import cv2
import numpy as np
from skimage.feature import hog
from skimage import exposure

# Görev 3: HOG (Histogram of Oriented Gradients) özniteliklerinin çıkarılması ve görselleştirilmesi

klasor_yolu = os.path.dirname(os.path.abspath(__file__))
resim = cv2.imread(os.path.join(klasor_yolu, 'resim.jpg'), cv2.IMREAD_GRAYSCALE)

# Hücre yapısının görsel olarak seçilebilmesi için resim biraz küçültülüyor
resim = cv2.resize(resim, (640, int(resim.shape[0] * 640 / resim.shape[1])))

oznitelikler, hog_resmi = hog(
    resim,
    orientations=9,            # 0-180 derece 9 yön kutusuna bölünür
    pixels_per_cell=(8, 8),    # her hücre 8x8 piksel
    cells_per_block=(2, 2),    # 2x2 hücrelik bloklarda normalizasyon
    block_norm='L2-Hys',
    visualize=True,
)

# HOG resmi çok koyu çıktığı için kontrast açılıyor
hog_gorsel = exposure.rescale_intensity(hog_resmi, in_range=(0, hog_resmi.max() / 4), out_range=(0, 255))
hog_gorsel = hog_gorsel.astype(np.uint8)

yan_yana = np.hstack([resim, hog_gorsel])
cv2.imwrite(os.path.join(klasor_yolu, 'gorev3_hog.png'), hog_gorsel)
cv2.imwrite(os.path.join(klasor_yolu, 'gorev3_hog_karsilastirma.png'), yan_yana)

print('Resim boyutu        :', resim.shape)
print('HOG öznitelik sayısı:', oznitelikler.size)


"""
Yorum:
- HOG resminde her 8x8 hücre için, o hücredeki baskın kenar yönleri küçük çizgiler (yıldız desenleri)
  olarak çizilir. Çizgi ne kadar parlaksa o yöndeki gradyan o kadar güçlüdür.
- Düz bölgelerde neredeyse hiç çizgi yoktur; nesne sınırlarında ise kenara paralel, belirgin çizgiler
  görülür. Böylece resim, nesnelerin kaba şekil/siluet bilgisini taşıyan bir yön haritasına dönüşür.
- Öznitelik vektörü çok uzundur (binlerce boyut) çünkü her blok için 2x2x9 = 36 değer üretilir ve
  bloklar kayarak üst üste biner. Bu vektör genelde SVM gibi bir sınıflandırıcıya verilir
  (klasik kullanım: yaya tespiti).
"""
