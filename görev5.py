import os
import cv2

# Görev 5: ORB (Oriented FAST and Rotated BRIEF) özniteliklerinin çıkarılması ve görselleştirilmesi

klasor_yolu = os.path.dirname(os.path.abspath(__file__))
resim = cv2.imread(os.path.join(klasor_yolu, 'resim.jpg'))
gri = cv2.cvtColor(resim, cv2.COLOR_BGR2GRAY)

orb = cv2.ORB_create(nfeatures=1000)
anahtar_noktalar, tanimlayicilar = orb.detectAndCompute(gri, None)

zengin = cv2.drawKeypoints(resim, anahtar_noktalar, None,
                           flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
sade = cv2.drawKeypoints(resim, anahtar_noktalar, None, color=(0, 0, 255))

cv2.imwrite(os.path.join(klasor_yolu, 'gorev5_orb_zengin.png'), zengin)
cv2.imwrite(os.path.join(klasor_yolu, 'gorev5_orb_noktalar.png'), sade)

print('ORB anahtar nokta sayısı:', len(anahtar_noktalar))
print('Tanımlayıcı matrisi boyutu:', tanimlayicilar.shape, tanimlayicilar.dtype)  # (N, 32) uint8 = 256 bit


"""
Yorum:
- ORB, anahtar noktaları FAST köşe dedektörüyle bulur, Harris skoruna göre en iyi N tanesini seçer
  ve bunu bir ölçek piramidinde tekrarlar (çemberlerin farklı boyutlarda olması bu yüzdendir).
- Her noktaya yoğunluk merkezine (intensity centroid) göre bir yön verilir, BRIEF tanımlayıcısı
  bu yöne göre döndürülür. Böylece dönmeye karşı dayanıklı hale gelir.
- Tanımlayıcı 32 baytlık (256 bit) ikili bir dizidir; eşleştirme Hamming mesafesiyle (XOR + bit sayma)
  yapıldığı için SIFT'e göre çok daha hızlıdır.
- SIFT ile kıyaslandığında noktalar köşelerde daha yoğun kümelenir, dağılım daha az düzgündür;
  ancak hesaplama süresi belirgin şekilde kısadır ve patent/lisans sorunu yoktur.
"""
