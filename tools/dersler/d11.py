from ders_uret import U, C, K, KONUM, SONUC

DERS = {
    'no': 11, 'kisa': 'Yerleşimler (Layout)',
    'baslik': 'Yerleşimler (ViewGroup / Layout)',
    'ozet': 'ConstraintLayout, LinearLayout (yatay/dikey), RelativeLayout ve FrameLayout; Convert view ile yerleşim değiştirme, layout_gravity.',
    'video': ('SdJPZSBYkfQ', 11), 'sure': 'yaklaşık 2 ders saati',
    'kazanim': ['Yerleşimin (layout) görevini açıklar.', 'Component Tree\'den yerleşim türünü değiştirir (Convert view).',
                'ConstraintLayout, LinearLayout, RelativeLayout ve FrameLayout farklarını açıklar.', 'FrameLayout\'ta layout_gravity ile görünüm konumlandırır.'],
    'hazirlik': ['Ders 9\'da eklenen ' + C('meb_logo') + ' resminin projede olduğunu kontrol et (ImageView için).',
                 'Tahtaya dört yerleşimin küçük çizimlerini hazırla (yan yana, alt alta, birbirine bağlı, üst üste).'],
    'giris': ('Bir sınıftaki sıraları kaç farklı şekilde dizebiliriz? (yan yana, alt alta, U şeklinde, gruplar hâlinde)',
              'Birçok şekilde. Ekrandaki görünümleri dizmenin de farklı yolları var; bunlara yerleşim (layout) diyoruz. Bugün dört yerleşimi deneyeceğiz.'),
    'bolumler': [
        ('Bölüm 1 · Yerleşim nedir?', [
            {'baslik': 'Yerleşimler ve Convert view', 'dk': 8, 'bloklar': [
                ('anlat', ['Yerleşim (layout), görünümlerin ekranda nasıl konumlandırılacağını kontrol eden kapsayıcıdır. Alt görünümler TextView, Button ya da ImageView gibi görünümlerdir.',
                           'Kullanıcı arayüzü tasarlamak için Android SDK bize yerleşimler sağlar. En çok kullanılanlar: ConstraintLayout yani kısıtlamalı yerleşim, LinearLayout yani doğrusal yerleşim (yatay ve dikey), RelativeLayout yani bağıl yerleşim ve FrameLayout yani çerçeve yerleşim.']),
                ('goster', [
                    f'{U("Design")} → Palette → {U("Layouts")} grubunu aç; listedeki yerleşimleri göster.' + KONUM('Tasarım haritasında 1'),
                    f'{U("Component Tree")} kapalıysa sol kenardaki {U("Component Tree")} sekmesine tıklayıp aç.' + KONUM('Tasarım haritasında 2'),
                    f'En üstteki {U("ConstraintLayout")} satırına <strong>sağ tıkla</strong> → {U("Convert view...")}.' + SONUC('Yerleşim türlerinin listelendiği küçük bir pencere açılır.'),
                    f'Listeyi göster, şimdilik {U("Cancel")}.',
                ]),
                ('table', ['Yerleşim', 'Türkçesi', 'Görünümleri nasıl dizer?'], [
                    [C('ConstraintLayout'), 'Kısıtlamalı yerleşim', 'Kenarlara ve birbirine kısıtlamalarla bağlayarak, istenen yere'],
                    [C('LinearLayout'), 'Doğrusal yerleşim', 'Tek satırda yan yana (horizontal) ya da tek sütunda alt alta (vertical)'],
                    [C('RelativeLayout'), 'Bağıl yerleşim', 'Kenarlara ya da birbirine göre (altında, sağında...)'],
                    [C('FrameLayout'), 'Çerçeve yerleşim', 'Üst üste; konum layout_gravity ile verilir'],
                ]),
                ('not', 'RelativeLayout Palette\'in Layouts listesinde görünmeyebilir (Legacy grubundadır); Convert view penceresinde bulunur.'),
            ]},
        ]),
        ('Bölüm 2 · Dört yerleşim', [
            {'baslik': 'ConstraintLayout', 'dk': 12, 'bloklar': [
                ('anlat', ['ConstraintLayout en yeni ve en çok kullanılan yerleşimdir. Esnek olduğu için alt görünümleri istenilen yere konumlandırır ve çoğu ihtiyacı karşılar.',
                           'Basit kısıtlamalarla, bileşenleri iç içe koymadan hızlı ve kolay arayüz tasarlanabilir. Tüm ekranı başka bir yerleşime gerek duymadan sürükle-bırakla tasarlayabiliyoruz.']),
                ('goster', [
                    f'Hello World!\'ü sil. Palette → {U("Common")}\'dan {U("TextView")}, {U("Button")} ve {U("ImageView")} (resim: {U("meb_logo")}) ekle.',
                    'TextView\'in üst ve sol tutamaçlarını kenarlara bağla.' + SONUC('Kırmızı ünlem sarı üçgene döner: hatadan uyarıya geçtik.'),
                    f'{U("Clear All Constraints")} → ardından {U("Infer Constraints")}.' + SONUC('Hepsine otomatik kısıtlama eklenir.'),
                    'Beğenmediğin bir kısıtlama çizgisinin ucuna tıklayıp ' + K('Delete') + ' ile sil; tutamacı elle başka yere (ör. TextView\'i ImageView\'in altına) bağla.',
                    f'{U("Split")} ile kodu göster: ConstraintLayout içinde 3 görünüm ve kısıtlama satırları; en sonda {C("</androidx.constraintlayout.widget.ConstraintLayout>")}.',
                    'Çalıştır.' + SONUC('Görünümler tasarımdaki yerlerinde.'),
                ]),
                ('ek', 'ConstraintLayout 2017\'de yayınlanan bir AndroidX kütüphanesidir; Android sürümünden bağımsız olarak eski telefonlarda da çalışır. (Videoda Android 7 ile geldiği söyleniyor; aynı döneme denk gelir.)'),
                ('sor', 'Instagram\'ın profil sayfasını düşünün: profil fotoğrafı solda, takipçi sayıları sağında, altında isim. Bu tasarım için hangi yerleşim en uygun?',
                 'ConstraintLayout: her öğeyi birbirine ve kenarlara bağlayarak tek yerleşimle yapılabilir.'),
            ]},
            {'baslik': 'LinearLayout (yatay ve dikey)', 'dk': 10, 'bloklar': [
                ('goster', [
                    'Tüm görünümleri seçip sil (Component Tree\'de ilkine tıkla, ' + K('Shift') + ' ile sonuncuya tıkla, ' + K('Delete') + ').',
                    f'Component Tree\'de {U("ConstraintLayout")}\'a sağ tıkla → {U("Convert view...")} → {U("LinearLayout")} → {U("Apply")}.' + SONUC(f'Kökte {U("LinearLayout (horizontal)")} yazar.'),
                    f'Sırayla {U("TextView")}, {U("Button")}, {U("ImageView")} ve bir {U("TextView")} daha sürükle.' + SONUC('Hepsi tek satırda yan yana dizilir.'),
                    f'Component Tree\'de {U("LinearLayout")}\'a sağ tıkla → {U("LinearLayout")} → {U("Convert orientation to vertical")}.' + SONUC('Görünümler alt alta dizilir.'),
                ]),
                ('anlat', ['LinearLayout, alt görünümleri tek bir satıra yan yana ya da tek bir sütuna alt alta yerleştirir. Horizontal yatay, vertical dikeydir.',
                           'Unutmayalım: yerleşimleri iç içe de kullanabiliyoruz; ConstraintLayout\'un içinde LinearLayout gibi.']),
                ('code', 'LinearLayout (dikey) kodu', '''<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="TextView" />

    <Button
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Button" />

</LinearLayout>''', 'xml', (3,)),
                ('guncel', 'Telefonun Ayarlar menüsü (alt alta satırlar) dikey LinearLayout\'a; alttaki “Ana sayfa · Ara · Profil” menüsü yatay LinearLayout\'a benzer.'),
                ('sor', 'Yatay LinearLayout\'a çok fazla düğme eklersek ne olur?', 'Tek satırda dizildikleri için sonuncular ekranın dışına taşar, görünmez. Bu yüzden çok öğe için dikey yerleşim ya da kaydırılabilir yapı kullanılır.'),
            ]},
            {'baslik': 'RelativeLayout', 'dk': 8, 'bloklar': [
                ('goster', [
                    'Görünümleri sil. Kök yerleşime sağ tıkla → ' + U('Convert view...') + ' → ' + U('RelativeLayout') + ' → ' + U('Apply') + '.',
                    'Bir TextView, bir Button ve bir ImageView (meb_logo) sürükle.' + SONUC('Bırakılan yere göre kenar uzaklıkları otomatik ayarlanır.'),
                    'ImageView\'i sürükleyip butonun altına yaklaştır; yeşil yardımcı çizgi çıkınca bırak.' + SONUC('Resim butona bağlanır.'),
                    'Butonu taşı.' + SONUC('Ona bağlı resim de onunla birlikte yer değiştirir.'),
                    'Çalıştır.',
                ]),
                ('anlat', ['RelativeLayout, ConstraintLayout\'a benzer. Alt görünümler kenar uzaklıklarına göre yerleştirilebildiği gibi birbirine bağlı olarak da yerleştirilebilir. Butonu taşıdığımızda ona bağlı resim de yer değiştiriyor.']),
                ('code', 'RelativeLayout\'ta birbirine bağlı görünüm (örnek)', '''<ImageView
    android:id="@+id/imageView"
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:layout_below="@+id/button"
    android:layout_marginTop="16dp"
    app:srcCompat="@drawable/meb_logo" />''', 'xml', (4,)),
            ]},
            {'baslik': 'FrameLayout ve layout_gravity', 'dk': 10, 'bloklar': [
                ('goster', [
                    'Görünümleri sil. Kök yerleşime sağ tıkla → ' + U('Convert view...') + ' → ' + U('FrameLayout') + ' → ' + U('Apply') + '.',
                    'Bir TextView, bir Button ve bir ImageView sürükle.' + SONUC('Hepsi sol üstte üst üste biner.'),
                    f'ImageView\'i seç; Attributes\'ta {U("layout_gravity")}\'nin yanındaki bayrak simgesine tıkla, {U("center")}\'ı işaretle → {U("Apply")}.' + SONUC('Resim ekranın ortasına gider.'),
                    f'Button\'ı seç; {U("layout_gravity")} → {U("top")} ve {U("end")} (ya da {U("right")}).' + SONUC('Düğme sağ üst köşeye gider.'),
                    f'TextView\'i seç; {U("layout_gravity")} → {U("bottom")} ve {U("start")} (ya da {U("left")}).' + SONUC('Yazı sol alt köşeye gider.'),
                ]),
                ('anlat', ['FrameLayout, alt görünümleri en basit şekilde düzenleyen yerleşimdir. Görünümlerin konumu android:layout_gravity niteliğiyle verilir. Bu nitelik atanmazsa görünümler üst üste biner.']),
                ('code', 'FrameLayout içinde konumlandırma', '''<ImageView
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:layout_gravity="center"
    app:srcCompat="@drawable/meb_logo" />

<Button
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:layout_gravity="top|end"
    android:text="Button" />''', 'xml', (3, 9)),
                ('guncel', 'Video oynatıcılar: videonun üzerinde ortada oynat düğmesi, sağ altta tam ekran düğmesi durur. Bu “üst üste ama farklı köşelerde” düzen FrameLayout mantığıdır.'),
                ('sor', 'FrameLayout\'ta layout_gravity vermezsek görünümler nerede durur?', 'Hepsi sol üst köşede üst üste biner.'),
            ]},
            {'baslik': 'Kapanış ve çıkış bileti', 'dk': 4, 'bloklar': [
                ('anlat', ['Yerleşimler ve görünümler konusu bu şekilde. Bir sonraki dersimizde Java kodlamaya başlayacağız.']),
                ('cikis', ['Görünümleri tek satırda yan yana dizen yerleşim hangisidir?', 'Yerleşim türü hangi panelden, nasıl değiştirilir?', 'FrameLayout\'ta görünüm hangi nitelikle konumlandırılır?'],
                 '1. LinearLayout (horizontal) · 2. Component Tree\'de köke sağ tık → Convert view · 3. android:layout_gravity'),
            ]},
        ]),
    ],
    'tekrar': [
        ('Yerleşim (layout) nedir?', 'Görünümlerin ekranda nasıl konumlanacağını kontrol eden kapsayıcıdır.'),
        ('En çok kullanılan yerleşim hangisidir, neden?', 'ConstraintLayout; esnek ve çoğu ihtiyacı tek başına karşılar.'),
        ('LinearLayout\'un iki yönü nedir?', 'horizontal (yatay) ve vertical (dikey).'),
        ('RelativeLayout\'un özelliği nedir?', 'Görünümler kenarlara ya da birbirine göre yerleştirilir.'),
        ('FrameLayout\'ta layout_gravity verilmezse ne olur?', 'Görünümler üst üste biner.'),
        ('Yerleşimler iç içe kullanılabilir mi?', 'Evet.'),
    ],
}
