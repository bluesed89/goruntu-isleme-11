import os
import cv2
import numpy as np

# Görev 1: Her pikselin nxn komşuluğu için 8 seleli (bin) parlaklık histogramı
# oluşturup, pikseli histogramın en yüksek değerli selesinin id'si (0-7) ile etiketleme.

klasor_yolu = os.path.dirname(os.path.abspath(__file__))
resim = cv2.imread(os.path.join(klasor_yolu, 'resim.jpg'), cv2.IMREAD_GRAYSCALE)


def baskin_sele_resmi(gri, n=7, sele_sayisi=8):
    # 0-255 parlaklığı 8 seleye böl: her sele 32 parlaklık değeri genişliğinde
    sele_genisligi = 256 // sele_sayisi
    sele_id = gri // sele_genisligi

    # Her sele için: komşulukta o seleye düşen piksel sayısı.
    # Kutu filtresi (normalize=False) nxn penceredeki toplamı verir,
    # yani her pikselin komşuluk histogramının o selesindeki değeri olur.
    histogramlar = np.zeros((sele_sayisi,) + gri.shape, dtype=np.float32)
    for b in range(sele_sayisi):
        maske = (sele_id == b).astype(np.float32)
        histogramlar[b] = cv2.boxFilter(maske, -1, (n, n), normalize=False,
                                        borderType=cv2.BORDER_REFLECT)

    # En yüksek değerli selenin id'si (eşitlikte küçük id seçilir)
    return np.argmax(histogramlar, axis=0).astype(np.uint8)


for n in (3, 7, 15):
    etiketler = baskin_sele_resmi(resim, n=n)
    # id değerleri 0-7 arası olduğu için görünür olması adına 32 ile çarpılıyor (0-224)
    cikti = (etiketler.astype(np.uint16) * 32).astype(np.uint8)
    dosya = os.path.join(klasor_yolu, f'gorev1_baskin_sele_n{n}.png')
    cv2.imwrite(dosya, cikti)
    print(f'n={n}: kaydedildi -> {os.path.basename(dosya)}')

cv2.imwrite(os.path.join(klasor_yolu, 'gorev1_gri.png'), resim)


"""
İnceleme:
- Çıktı resim, orijinalin 8 parlaklık seviyesine indirilmiş (posterize edilmiş) hali gibi görünür.
  Her piksel artık kendi değerini değil, komşuluğunda en çok bulunan parlaklık aralığını temsil eder.
- Bu işlem bir "mod (çoğunluk) filtresi" gibi çalışır: tekil gürültü pikselleri ve küçük detaylar
  komşuluktaki baskın parlaklığa çekildiği için kaybolur, geniş ve düzgün bölgeler ise korunur.
- n büyüdükçe (3 -> 7 -> 15) bölgeler daha büyük ve düz lekelere dönüşür, ince kenarlar ve
  dokular silinir; resim bir bölütleme (segmentasyon) sonucuna benzemeye başlar.
- Ortalama filtreden farkı: kenarlarda iki bölgenin ortalaması alınmaz, baskın olan bölge seçildiği
  için kenarlar bulanıklaşmaz, keskin geçişler korunur.
- 32 ile çarpma sadece görselleştirme içindir; id değerleri 0-7 arasında kaldığından çarpılmasa
  resim neredeyse tamamen siyah görünürdü.
"""
