import os
import cv2

# Görev 4: SIFT (Scale-Invariant Feature Transform) özniteliklerinin çıkarılması ve görselleştirilmesi

klasor_yolu = os.path.dirname(os.path.abspath(__file__))
resim = cv2.imread(os.path.join(klasor_yolu, 'resim.jpg'))
gri = cv2.cvtColor(resim, cv2.COLOR_BGR2GRAY)

sift = cv2.SIFT_create()
anahtar_noktalar, tanimlayicilar = sift.detectAndCompute(gri, None)

# Zengin çizim: çemberin büyüklüğü noktanın ölçeğini, içindeki çizgi ise yönelimini gösterir
zengin = cv2.drawKeypoints(resim, anahtar_noktalar, None,
                           flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
sade = cv2.drawKeypoints(resim, anahtar_noktalar, None, color=(0, 255, 0))

cv2.imwrite(os.path.join(klasor_yolu, 'gorev4_sift_zengin.png'), zengin)
cv2.imwrite(os.path.join(klasor_yolu, 'gorev4_sift_noktalar.png'), sade)

print('SIFT anahtar nokta sayısı:', len(anahtar_noktalar))
print('Tanımlayıcı matrisi boyutu:', tanimlayicilar.shape)  # (nokta sayısı, 128)


"""
Yorum:
- SIFT, farklı ölçeklerde Gauss farkı (DoG) piramidi oluşturup uç noktaları anahtar nokta olarak seçer.
  Bu yüzden resimde hem küçük çemberler (ince detaylar) hem büyük çemberler (geniş yapılar) görülür.
- Her noktaya baskın gradyan yönüne göre bir yönelim atanır (çemberin içindeki çizgi); tanımlayıcı
  bu yöne göre hesaplandığı için resim döndürülse de aynı nokta eşleşebilir.
- Her nokta 128 boyutlu (4x4 bölge x 8 yön) float bir tanımlayıcı ile temsil edilir.
- Noktalar köşe ve doku yoğun bölgelerde toplanır; düz bölgelerde (gökyüzü vb.) neredeyse hiç yoktur.
"""
