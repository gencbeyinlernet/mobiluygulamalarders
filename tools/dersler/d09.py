from ders_uret import U, C, K, KONUM, SONUC

DERS = {
    'no': 9, 'kisa': 'ImageView',
    'baslik': 'Temel View Sınıfları 4: ImageView',
    'ozet': 'Resim gösteren ImageView görünümü, projeye kendi resmini ekleme ve maxHeight, maxWidth, srcCompat, scaleType, tint nitelikleri.',
    'video': ('4OCFir0Wz5Q', 9),
    'kazanim': ['ImageView ile hazır bir resim gösterir.', 'Projeye kendi resmini (drawable) ekler.',
                'scaleType değerlerinin farkını açıklar.', 'maxHeight, maxWidth ve tint niteliklerini kullanır.'],
    'hazirlik': ['Emülatörü başlat.', 'Kullanılacak resmi (ör. okul ya da MEB logosu, PNG) bilgisayara indir; dosya adını küçük harf ve Türkçe karaktersiz yap: ' + C('meb_logo.png') + '.',
                 'scaleType denemeleri için bu sayfadaki tabloyu yanında bulundur.'],
    'giris': ('Instagram\'da bir fotoğrafı profil resmi yaparken neden “kırp” ekranı çıkıyor? Fotoğraf kutuya nasıl sığdırılıyor?',
              'Resim ile kutunun oranları farklı olduğu için resim ya kırpılır, ya küçültülür ya da kutuya göre esnetilir. Android\'de bunu ImageView\'in scaleType niteliği belirler; bugün deneyeceğiz.'),
    'bolumler': [
        ('Bölüm 1 · ImageView ekleme', [
            {'baslik': 'ImageView nedir?', 'dk': 3, 'bloklar': [
                ('anlat', ['Mobil uygulamalar dersimize temel görünüm sınıfları 4 konusuyla devam ediyoruz. Bu dersimizde ImageView\'e değineceğiz.',
                           'ImageView, kullanıcı arayüzünde resim gösterilmesi gerektiğinde kullanılan görünümdür.']),
                ('guncel', 'Instagram\'daki gönderi fotoğrafları, WhatsApp\'taki profil resimleri, e-ticaret uygulamalarındaki ürün resimleri birer ImageView ile gösterilir.'),
            ]},
            {'baslik': 'Hazır resimle ImageView ekleme', 'dk': 6, 'bloklar': [
                ('goster', [
                    f'{U("activity_main.xml")} → {U("Design")}. Palette\'te {U("Common")} grubuna tıkla.' + KONUM('Tasarım haritasında 1'),
                    f'Listede 3. sıradaki {U("ImageView")}\'i sürükleyip ekrana bırak.' + SONUC(f'{U("Pick a Resource")} (resim seç) penceresi açılır.'),
                    f'Listeden hazır bir resim seç (ör. {U("ic_launcher_foreground")} ya da arama kutusuna {C("star")} yazıp yıldız) → {U("OK")}.' + SONUC('Resim tasarıma eklenir.'),
                    f'Kısıtlama araç çubuğundaki {U("Infer Constraints")}\'e tıkla.' + KONUM('Tasarım haritasında 4') + SONUC('Kırmızı ünlem kaybolur.'),
                    f'Yeşil {U("▶")} ile çalıştır.' + SONUC('Emülatörde resim görünür.'),
                ]),
                ('anlat', ['ImageView\'i yerleştirdikten sonra bizden resim seçmemizi istiyor. ConstraintLayout\'ta olduğumuz için en az iki kısıtlama belirtmemiz gerekiyor; Infer Constraints ile bunu yapıyoruz.']),
            ]},
        ]),
        ('Bölüm 2 · Kendi resmini ekleme', [
            {'baslik': 'Resmi drawable klasörüne kopyalama', 'dk': 8, 'bloklar': [
                ('anlat', ['Peki dışarıdan, kendi istediğimiz bir resmi uygulamamızda göstermek istersek ne yapmamız gerekiyor? Örneğin Milli Eğitim\'in logosunu yerleştirelim.']),
                ('goster', [
                    f'Bilgisayardaki resim dosyasına sağ tıkla → {U("Kopyala")} (ya da tarayıcıda resme sağ tıkla → {U("Resmi kopyala")}).',
                    f'Sol paneldeki {U("Project")}\'i aç; {U("app → res → drawable")} klasörünü bul.' + KONUM('Ana haritada 5'),
                    f'{U("drawable")} klasörüne sağ tıkla → {U("Paste")} (ya da {K("Ctrl","V")}).' + SONUC('Hangi klasöre konacağını soran pencere çıkarsa ' + U('drawable') + '\'ı seç (' + U('drawable-v24') + ' değil) → OK.'),
                    f'Dosya adı penceresinde adın {C("meb_logo.png")} gibi olduğunu kontrol et → {U("OK")}.' + SONUC(f'{U("drawable")} klasöründe {U("meb_logo.png")} görünür.'),
                ]),
                ('not', f'<p>Android\'de kaynak dosya adları <strong>yalnızca küçük harf, rakam ve alt çizgi</strong> içerebilir ve harfle başlamalıdır. {C("MEB logo.png")} gibi büyük harfli ya da boşluklu bir ad derleme hatası verir; {C("meb_logo.png")} yazın.</p>'),
                ('sor', 'İnternette bulduğumuz her resmi uygulamamızda kullanabilir miyiz?',
                 'Hayır. Resimlerin telif hakkı vardır. Kendi çektiğimiz resimleri, kullanım izni verilen (ücretsiz lisanslı) resimleri ya da kurumun izin verdiği logoları kullanmalıyız.'),
            ]},
            {'baslik': 'Kendi resmini gösterme', 'dk': 5, 'bloklar': [
                ('goster', [
                    f'Palette → {U("Common")} → {U("ImageView")}\'i TextView\'in altına sürükle.',
                    f'Resim penceresinde {U("meb_logo")}\'yu seç → {U("OK")}.',
                    f'{U("Infer Constraints")} → yeşil {U("▶")}.' + SONUC('Emülatörde iki resim birlikte görünür.'),
                    f'Hello World! yazısını seçip {K("Delete")} ile sil, tekrar {U("Infer Constraints")} ve çalıştır.' + SONUC('Yazı artık ekranda yok.'),
                ]),
                ('anlat', ['İster hazır resimleri ister kendi seçtiğimiz resimleri uygulamamıza yerleştirebiliyoruz.']),
            ]},
        ]),
        ('Bölüm 3 · ImageView nitelikleri', [
            {'baslik': 'maxHeight, maxWidth ve srcCompat', 'dk': 6, 'bloklar': [
                ('goster', [
                    f'Sağ üstten {U("Split")}. Palette ve Component Tree\'yi kapatıp kod alanını genişlet.',
                    f'Logo ImageView\'inin içine yeni satır aç, {C("android:maxHeight")} yaz, öneriden seç, değer: {C("100dp")}.',
                    f'Yeni satıra {C("android:maxWidth")}, değer: {C("100dp")}.',
                    f'{C("app:srcCompat")} satırını göster: resmin kaynağı burada yazılıdır.',
                ]),
                ('code', 'Logo ImageView (örnek)', '''<ImageView
    android:id="@+id/imageView2"
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:adjustViewBounds="true"
    android:maxWidth="100dp"
    android:maxHeight="100dp"
    app:srcCompat="@drawable/meb_logo"
    app:layout_constraintEnd_toEndOf="parent"
    app:layout_constraintStart_toStartOf="parent"
    app:layout_constraintTop_toTopOf="parent" />''', 'xml', (4, 5, 6, 7)),
                ('anlat', ['maxHeight resmin olabilecek en büyük yüksekliğini, maxWidth en büyük genişliğini belirler. srcCompat ile drawable klasöründeki meb_logo resmini göster dedik; resmi kodla da seçebiliyoruz.']),
                ('not', f'maxWidth ve maxHeight\'ın etkili olması için {C("android:adjustViewBounds=\"true\"")} satırı da gerekir. Videoda bu satır yok; resim küçülmüyorsa ekle.'),
            ]},
            {'baslik': 'scaleType: resmi kutuya sığdırma', 'dk': 12, 'bloklar': [
                ('anlat', ['Çok kullanacağımız nitelik android:scaleType. Resmin, ImageView\'in çerçevesi içinde nasıl ölçekleneceğini ve nereye yerleşeceğini belirler.']),
                ('goster', [
                    f'ImageView\'in genişlik ve yüksekliğini farklı yap (ör. {C("layout_width=\"300dp\"")}, {C("layout_height=\"150dp\"")}) ki farklar görünsün.',
                    f'Yeni satıra {C("android:scaleType")} yaz, {K("Tab")}; öneri listesinden {C("center")}\'ı seç.' + SONUC('Resim çerçevenin ortasında, ölçeklenmeden durur.'),
                    'Değeri sırayla tablodaki değerlerle değiştir; her seferinde tasarımdaki değişikliği göster.',
                    f'Sonra emülatörde çalıştırıp en beğendiğin değeri göster.',
                ]),
                ('table', ['Değer', 'Ne yapar?'], [
                    [C('center'), 'Resmi ortaya koyar, ölçekleme yapmaz.'],
                    [C('centerCrop'), 'Resmi oranını koruyarak eşit büyütür, çerçeveyi tamamen doldurur, taşan kısmı keser.'],
                    [C('centerInside'), 'Resmi ortalar; gerekirse küçültür, kenarları çerçeveye taşmaz.'],
                    [C('fitCenter'), 'Oranı koruyarak çerçeveye sığdırır, ortalar (varsayılan).'],
                    [C('fitStart'), 'Oranı koruyarak sığdırır, başa (üst/sol) yaslar.'],
                    [C('fitEnd'), 'Oranı koruyarak sığdırır, sona (alt/sağ) yaslar.'],
                    [C('fitXY'), 'Oranı bozarak çerçevenin tamamını doldurur.'],
                    [C('matrix'), 'Resmi kendi boyutlarıyla, görüntü matrisine göre çizer.'],
                ]),
                ('sor', 'Instagram\'da kare kutuda gösterilen yatay bir fotoğrafın kenarları kesiliyor. Bu hangi scaleType\'a benziyor?',
                 'centerCrop: kutuyu tamamen doldurur, taşan kenarları keser. fitXY olsaydı fotoğraf ezilmiş/uzamış görünürdü.'),
                ('not', 'Videoda “center yazınca kısıtlama vermeden resim ortaya geldi” deniyor. scaleType resmi yalnızca ImageView\'in çerçevesi içinde konumlar; ImageView\'in ekrandaki yerini her zaman kısıtlamalar belirler.'),
            ]},
            {'baslik': 'tint: resmi renklendirme', 'dk': 4, 'bloklar': [
                ('goster', [
                    f'Hazır resimli (yıldız) ImageView\'e yeni satır: {C("android:tint=\"#FFFF0000\"")}.' + SONUC('Resim kırmızıya boyanır.'),
                ]),
                ('anlat', ['android:tint ile resmi renklendirebiliyoruz. Bunun dışında matrix gibi değerler de var. ImageView konumuz bu kadar.']),
                ('guncel', 'Uygulamalardaki simgeler (kalp, ev, arama) çoğu zaman tek bir resimdir; seçilince tint ile renkleri değişir. Instagram\'da beğenilen kalbin kırmızı olması gibi.'),
                ('ek', f'Yeni sürümlerde {C("app:tint")} kullanılması önerilebilir; Android Studio uyarı verirse öneriyi kabul et.'),
            ]},
            {'baslik': 'Kapanış ve çıkış bileti', 'dk': 4, 'bloklar': [
                ('anlat', ['ImageView ile hazır ve kendi resimlerimizi gösterdik; scaleType ile resmi kutuya nasıl sığdıracağımızı gördük. Dersimizi dinlediğiniz için teşekkür ediyorum.']),
                ('cikis', ['Kendi resmimizi hangi klasöre koyarız?', 'Resim dosya adında hangi karakterler kullanılabilir?', 'Resmi oranını bozarak kutuya tamamen dolduran scaleType hangisidir?'],
                 '1. res/drawable · 2. Küçük harf, rakam, alt çizgi · 3. fitXY'),
            ]},
        ]),
    ],
    'tekrar': [
        ('ImageView ne işe yarar?', 'Kullanıcı arayüzünde resim gösterir.'),
        ('Projeye eklenen resimler hangi klasöre konur?', 'res/drawable'),
        ('Resim dosya adları nasıl olmalıdır?', 'Küçük harf, rakam ve alt çizgi; harfle başlamalı.'),
        ('Resmin kaynağı hangi nitelikte yazılır?', C('app:srcCompat') + ' (ya da ' + C('android:src') + ')'),
        ('maxHeight ve maxWidth ne belirler?', 'Resmin en büyük yüksekliğini ve genişliğini.'),
        ('centerCrop ile fitXY farkı nedir?', 'centerCrop oranı koruyup taşan kısmı keser; fitXY oranı bozarak doldurur.'),
        ('tint ne işe yarar?', 'Resmi renklendirir.'),
    ],
}
