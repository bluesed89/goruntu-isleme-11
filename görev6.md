# Görev 6: Öznitelik Çıkarma Yöntemlerinin Avantaj ve Dezavantajları

Öznitelik çıkarma yöntemleri iki gruba ayrılabilir:
- **Yerel (anahtar nokta tabanlı):** FAST, BRIEF, ORB, SIFT. Resimde belirli noktaları bulur ve/veya tanımlar. Nesne eşleştirme, panorama, SLAM gibi işlerde kullanılır.
- **Global / bölgesel (yoğun):** HOG, LBP, Renk Histogramı. Resmin tamamını veya bir pencereyi tek bir vektörle özetler. Sınıflandırma ve tespit işlerinde kullanılır.


## 1. FAST (Features from Accelerated Segment Test)
Sadece **köşe dedektörüdür**, tanımlayıcı üretmez. Bir pikselin etrafındaki 16 piksellik çemberde, art arda en az N (genelde 9 veya 12) pikselin merkezden belirgin şekilde daha parlak ya da daha koyu olup olmadığına bakar.

**Avantajları:**
- Çok hızlıdır, gerçek zamanlı uygulamalar (video, robotik, SLAM) için uygundur.
- Basit karşılaştırmalarla çalıştığı için gömülü sistemlerde bile kullanılabilir.

**Dezavantajları:**
- Ölçek bilgisi yoktur, ölçek değişimine dayanıklı değildir.
- Yönelim (oryantasyon) hesaplamaz.
- Gürültüye duyarlıdır ve kenarlar boyunca çok sayıda zayıf köşe bulabilir (non-maximum suppression gerekir).
- Tek başına eşleştirme yapamaz, yanına bir tanımlayıcı gerekir.


## 2. BRIEF (Binary Robust Independent Elementary Features)
Sadece **tanımlayıcıdır**, nokta bulmaz. Anahtar noktanın etrafındaki yumuşatılmış yamada rastgele seçilmiş piksel çiftlerini karşılaştırır (p1 < p2 ise 1, değilse 0) ve 128/256/512 bitlik ikili bir dizi üretir.

**Avantajları:**
- Hesaplaması çok hızlıdır, bellekte çok az yer kaplar (256 bit = 32 bayt).
- Eşleştirme Hamming mesafesiyle (XOR + bit sayma) yapılır, bu da float vektörlere göre çok hızlıdır.

**Dezavantajları:**
- Dönmeye karşı dayanıklı değildir; resim birkaç dereceden fazla dönerse eşleşme bozulur.
- Ölçek değişimine dayanıklı değildir.
- Gürültüye duyarlıdır, bu yüzden önce Gauss yumuşatma gerekir.


## 3. ORB (Oriented FAST and Rotated BRIEF)
FAST ile nokta bulur, Harris skoruyla en iyilerini seçer, ölçek piramidi kullanır, her noktaya yoğunluk merkezine göre yön atar ve BRIEF tanımlayıcısını bu yöne göre döndürür.

**Avantajları:**
- Dönmeye ve (piramit sayesinde) belirli ölçüde ölçek değişimine dayanıklıdır.
- SIFT'e göre çok daha hızlıdır, gerçek zamanlı çalışabilir (ORB-SLAM gibi sistemlerde kullanılır).
- İkili tanımlayıcı olduğu için az bellek kullanır, Hamming mesafesiyle hızlı eşleştirilir.
- Patentsiz ve ücretsizdir.

**Dezavantajları:**
- Büyük ölçek farklarında, bulanıklıkta ve perspektif değişimlerinde SIFT kadar başarılı değildir.
- Noktalar yüksek kontrastlı köşelerde kümelenme eğilimindedir, resme düzgün dağılmaz.
- İkili tanımlayıcının ayırt ediciliği 128 boyutlu float SIFT tanımlayıcısından düşüktür.


## 4. HOG (Histogram of Oriented Gradients)
Resmi küçük hücrelere (ör. 8x8) böler, her hücrede gradyan yönlerinin büyüklükle ağırlıklandırılmış histogramını çıkarır, sonra hücreleri bloklar halinde normalize eder.

**Avantajları:**
- Nesnelerin şekil ve siluet bilgisini çok iyi yakalar (yaya ve araç tespitinde klasik yöntem).
- Blok normalizasyonu sayesinde aydınlatma ve gölge değişimlerine karşı dayanıklıdır.
- Küçük kaymalara ve deformasyonlara karşı belli bir tolerans gösterir.
- SVM gibi basit sınıflandırıcılarla birlikte iyi sonuç verir.

**Dezavantajları:**
- Dönmeye ve ölçek değişimine dayanıklı değildir; bu yüzden kayan pencere ve resim piramidiyle çalıştırılması gerekir, bu da yavaştır.
- Öznitelik vektörü çok uzundur (bu ödevdeki 640x426 resim için ~148.000 boyut).
- Renk bilgisini kullanmaz.
- Kalabalık sahnelerde ve kısmen kapanmış (occlusion) nesnelerde başarısı düşer.


## 5. SIFT (Scale-Invariant Feature Transform)
Gauss farkı (DoG) piramidinde ölçek-uzay uç noktalarını bulur, düşük kontrastlı ve kenar üzerindeki noktaları eler, her noktaya baskın gradyan yönünü atar ve 4x4 bölge x 8 yön = 128 boyutlu tanımlayıcı üretir.

**Avantajları:**
- Ölçek ve dönme değişimine karşı dayanıklıdır.
- Aydınlatma değişimine ve belli ölçüde perspektif değişimine dayanıklıdır.
- Tanımlayıcıları çok ayırt edicidir, eşleştirme doğruluğu yüksektir.
- Panorama birleştirme, nesne tanıma ve 3B yeniden oluşturma için uzun süre standart yöntem olmuştur.

**Dezavantajları:**
- Hesaplama maliyeti yüksektir, gerçek zamanlı uygulamalar için yavaştır.
- 128 boyutlu float tanımlayıcı çok bellek kullanır, eşleştirmesi (Öklid mesafesi) yavaştır.
- Dokusuz ve düz bölgelerde çok az nokta bulur.
- Patent süresi 2020'de doldu; öncesinde ticari kullanımı kısıtlıydı.


## 6. LBP (Local Binary Patterns)
Her pikselin komşularını merkez pikselle karşılaştırıp (komşu >= merkez ise 1) ikili bir kod üretir. Bu kodların histogramı doku tanımlayıcısı olarak kullanılır.

**Avantajları:**
- Hesaplaması çok basit ve hızlıdır.
- Sadece büyük/küçük karşılaştırması yaptığı için monoton aydınlatma değişimlerinden etkilenmez.
- Doku sınıflandırmada çok başarılıdır (yüz tanıma, kumaş/malzeme ayırt etme, tıbbi görüntüler).
- "Uniform" ve "rotation invariant" türleri ile kısa ve dönmeden bağımsız vektörler elde edilebilir.

**Dezavantajları:**
- Gürültüye çok duyarlıdır, merkezdeki küçük bir değişim bütün kodu değiştirebilir.
- Düz bölgelerde küçük parlaklık farkları rastgele kodlar üretir (bu ödevdeki asfaltta görüldüğü gibi).
- Sadece küçük komşuluğa baktığı için şekil ve global yapı bilgisi taşımaz.
- Temel hali ölçek değişimine dayanıklı değildir, farklı yarıçaplar (çok ölçekli LBP) gerekir.
- Renk bilgisi kullanmaz.


## 7. Renk Histogramı (Color Histogram)
Resimdeki piksellerin renk değerlerinin (RGB, HSV vb. her kanal veya kanal kombinasyonu için) dağılımını sayar.

**Avantajları:**
- Hesaplaması ve karşılaştırması çok kolay ve hızlıdır.
- Dönme, öteleme ve (normalize edilirse) ölçek değişimine tamamen dayanıklıdır, çünkü konum bilgisi kullanmaz.
- Kısmi kapanmalara karşı dayanıklıdır.
- Renk ağırlıklı problemlerde (resim arama, ten tespiti, nesne takibi - ör. MeanShift/CamShift) etkilidir.

**Dezavantajları:**
- Uzamsal bilgi yoktur: renkleri aynı ama yerleşimi farklı iki resim aynı histogramı verir.
- Aydınlatma değişimine duyarlıdır (HSV'de H kanalı kullanılarak kısmen azaltılabilir).
- Şekil ve doku bilgisi taşımaz.
- Seçilen sele (bin) sayısı sonucu çok etkiler: az sele ayırt ediciliği düşürür, çok sele gürültüye duyarlılığı artırır.


## Karşılaştırma Tablosu

| Yöntem | Tür | Ölçek dayanıklı | Dönme dayanıklı | Aydınlatma dayanıklı | Hız | Tanımlayıcı |
|---|---|---|---|---|---|---|
| FAST | Köşe dedektörü | Hayır | Hayır | Kısmen | Çok hızlı | Yok |
| BRIEF | Tanımlayıcı | Hayır | Hayır | Kısmen | Çok hızlı | 256 bit ikili |
| ORB | Dedektör + tanımlayıcı | Kısmen (piramit) | Evet | Kısmen | Hızlı | 256 bit ikili |
| SIFT | Dedektör + tanımlayıcı | Evet | Evet | Evet | Yavaş | 128 float |
| HOG | Yoğun / pencere | Hayır | Hayır | Evet (blok norm.) | Orta | Çok uzun float |
| LBP | Doku | Hayır (temel hali) | Uniform-RI ile evet | Evet (monoton) | Çok hızlı | 256 / 10 boyut histogram |
| Renk Histogramı | Global renk | Evet | Evet | Hayır | Çok hızlı | Sele sayısı kadar |


## Sonuç
- **Hız öncelikliyse** (gerçek zamanlı takip, mobil cihaz, SLAM): ORB (veya FAST + BRIEF).
- **Doğruluk öncelikliyse** (panorama, 3B yeniden oluşturma, farklı ölçek ve açılardan eşleştirme): SIFT.
- **Nesne/insan tespiti** (şekil önemli): HOG + SVM.
- **Doku sınıflandırma** (yüz, malzeme, tıbbi görüntü): LBP.
- **Renk ağırlıklı arama veya takip**: Renk histogramı.

Pratikte bu yöntemler çoğu zaman birlikte kullanılır. Örneğin HOG (şekil), LBP (doku) ve renk histogramı (renk) birleştirilerek daha güçlü bir öznitelik vektörü elde edilir. Günümüzde ise bu el yapımı özniteliklerin yerini büyük ölçüde CNN tabanlı öğrenilmiş öznitelikler almıştır. Yine de az veri, düşük işlem gücü veya açıklanabilirlik gerektiğinde klasik yöntemler hâlâ tercih edilir.
