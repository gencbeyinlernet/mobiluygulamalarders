from ders_uret import U, C, K, KONUM, SONUC

DERS = {
    'no': 10, 'kisa': 'CheckBox ve ProgressBar',
    'baslik': 'Temel View Sınıfları 5: CheckBox ve ProgressBar',
    'ozet': 'Onay kutusu (CheckBox) ve checked niteliği, RadioButton farkı; ilerleme çubuğu (ProgressBar) ve max, progress, indeterminate nitelikleri.',
    'video': ('NcvoaYBlK1Y', 10),
    'kazanim': ['CheckBox ekler ve checked niteliğini kullanır.', 'CheckBox ile RadioButton farkını açıklar.',
                'ProgressBar türlerini tanır.', 'max, progress ve indeterminate niteliklerini kullanır.'],
    'hazirlik': ['Emülatörü başlat.', 'Bir anket ya da kayıt formu örneğini (telefonda) göstermeye hazır ol.'],
    'giris': ('Bir siteye üye olurken “Sözleşmeyi okudum” kutusunu işaretlemeden “Kayıt ol” düğmesi neden çalışmaz? Bir dosya inerken ne kadar kaldığını nereden anlarsınız?',
              'Uygulama onay kutusunun işaretli olup olmadığını kontrol eder (CheckBox). İndirme durumunu da dolan bir çubuk gösterir (ProgressBar). Bugün bu iki görünümü öğreneceğiz.'),
    'bolumler': [
        ('Bölüm 1 · CheckBox (onay kutusu)', [
            {'baslik': 'CheckBox nedir?', 'dk': 3, 'bloklar': [
                ('anlat', ['Bu dersimizde iki görünümden bahsedeceğiz: CheckBox yani onay kutusu ve ProgressBar yani ilerleme çubuğu. Bunlardan sonra görünümler konusunu bitirip yerleşimler, yani ViewGroup konusuna geçeceğiz.',
                           'Onay kutuları, kullanıcıya seçenekler sunarak bunlardan istenilenlerin seçilmesini sağlayan görünüm türüdür.']),
            ]},
            {'baslik': 'İki CheckBox ekleme', 'dk': 6, 'bloklar': [
                ('goster', [
                    f'{U("Design")} modunda Palette → {U("Buttons")} grubuna tıkla.' + KONUM('Tasarım haritasında 1'),
                    f'{U("CheckBox")}\'ı iki kez sürükleyip alt alta bırak.' + SONUC('Component Tree\'de kırmızı ünlemler görünür.'),
                    f'İlk CheckBox\'ı seç; Attributes\'ta {U("text")}: {C("Bilişim Teknolojileri Alanı")}.',
                    f'İkinci CheckBox\'ın {U("text")}\'i: {C("Yazılım Geliştirme Dalı")}.',
                    f'Boş alana tıkla → {U("Infer Constraints")}.' + SONUC('Kırmızı ünlemler sarıya döner (Hardcoded text uyarısı).'),
                    f'Yeşil {U("▶")} ile çalıştır; emülatörde kutuları işaretleyip kaldır.' + SONUC('İkisi aynı anda işaretlenebilir.'),
                ]),
            ]},
            {'baslik': 'checked niteliği', 'dk': 5, 'bloklar': [
                ('goster', [
                    f'Sağ üstten {U("Split")}. İlk CheckBox\'a yeni satır: {C("android:checked=\"true\"")}.' + SONUC('Tasarımda kutu işaretli görünür.'),
                    'İkinci CheckBox\'a da aynısını yaz.',
                    f'Çalıştır.' + SONUC('Uygulama açıldığında iki kutu da işaretli gelir.'),
                ]),
                ('code', 'CheckBox (örnek)', '''<CheckBox
    android:id="@+id/checkBox"
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:checked="true"
    android:text="Bilişim Teknolojileri Alanı"
    app:layout_constraintStart_toStartOf="parent"
    app:layout_constraintTop_toTopOf="parent" />''', 'xml', (4,)),
                ('anlat', ['TextView\'de kullandığımız niteliklerin çoğu CheckBox\'ta da var. En çok kullanacağımız android:checked: kutunun işaretli gelmesi istenirse true, istenmezse false değeri atanır.']),
                ('guncel', 'Bir uygulama ilk açıldığında “Bildirimlere izin ver” kutusunun hazır işaretli gelmesi checked="true" ile yapılır.'),
            ]},
            {'baslik': 'CheckBox ile RadioButton farkı', 'dk': 4, 'bloklar': [
                ('anlat', ['Onay kutularını özellikle anketlerde, çok seçmeli durumlarda kolayca kullanabiliyoruz.',
                           'RadioButton\'dan farkı şu: RadioButton\'da tek seçenek seçilebiliyor, onay kutularında birden fazla seçenek seçilebiliyor. Onay kutusundaki seçime göre Java kodlarında değerlendirmeler yapabiliyoruz.']),
                ('table', ['', 'CheckBox', 'RadioButton'], [
                    ['Kaç seçenek seçilir?', 'Birden fazla', 'Yalnızca bir (RadioGroup içinde)'],
                    ['Örnek', '“İlgi alanlarınız: Spor, Müzik, Kitap”', '“Cinsiyet”, sınavda tek cevaplı soru'],
                ]),
                ('sor', 'Bir yemek uygulamasında pizzaya ekstra malzeme seçerken CheckBox mı RadioButton mı kullanılır? Pizza boyutu (küçük/orta/büyük) seçerken?',
                 'Ekstra malzemeler için CheckBox (birden fazla seçilebilir). Boyut için RadioButton (yalnızca biri seçilir).'),
                ('goster', [f'Tasarımdaki CheckBox\'ları seçip {K("Delete")} ile sil.']),
            ]},
        ]),
        ('Bölüm 2 · ProgressBar (ilerleme çubuğu)', [
            {'baslik': 'İki tür ProgressBar', 'dk': 5, 'bloklar': [
                ('goster', [
                    f'{U("Design")} → Palette → {U("Widgets")}.',
                    f'{U("ProgressBar")} (dairesel) ve {U("ProgressBar (Horizontal)")} (yatay çizgi) görünümlerini sürükleyip bırak.',
                    f'{U("Infer Constraints")} → çalıştır.' + SONUC('Dairesel olan sürekli döner; yatay olan boş bir çizgi olarak görünür.'),
                ]),
                ('anlat', ['ProgressBar, yapılan işlemin ilerleme durumunu göstermek için kullanılan işaretler olarak tanımlanabilir. İki türü var: biri yuvarlak dönen daire, biri düz çizgi şeklinde. Düz çizginin içi doldurulacak şekilde ayarlanabiliyor.']),
                ('guncel', 'Yuvarlak dönen halka: sayfa yüklenirken çıkan bekleme simgesi. Yatay çubuk: YouTube videosunun izlenme çubuğu, uygulama güncellemesi indirilirken dolan çubuk.'),
            ]},
            {'baslik': 'min/max, progress nitelikleri', 'dk': 8, 'bloklar': [
                ('goster', [
                    f'{U("Split")} moduna geç.',
                    f'Yatay ProgressBar\'a yeni satırlar ekle: {C("android:max=\"100\"")} ve {C("android:progress=\"40\"")}.' + SONUC('Çubuğun %40\'ı dolar.'),
                    f'{C("progress")} değerini {C("75")} yap.' + SONUC('Çubuk daha çok dolar.'),
                    f'Dairesel ProgressBar\'a {C("android:minHeight=\"100dp\"")} ve {C("android:minWidth=\"100dp\"")} yaz.',
                ]),
                ('code', 'Yatay ProgressBar (örnek)', '''<ProgressBar
    android:id="@+id/progressBar2"
    style="?android:attr/progressBarStyleHorizontal"
    android:layout_width="200dp"
    android:layout_height="wrap_content"
    android:max="100"
    android:progress="75"
    app:layout_constraintEnd_toEndOf="parent"
    app:layout_constraintStart_toStartOf="parent"
    app:layout_constraintTop_toTopOf="parent" />''', 'xml', (5, 6)),
                ('table', ['Nitelik', 'Ne yapar?'], [
                    [C('android:minHeight'), 'Görünümün en düşük yüksekliği'],
                    [C('android:minWidth'), 'Görünümün en düşük genişliği'],
                    [C('android:max'), 'Çubuğun en yüksek değeri (ör. 100)'],
                    [C('android:progress'), '0 ile max arasında, ilerlemenin ne kadar olduğu'],
                    [C('android:indeterminate'), 'true: belirsiz ilerleme (sürekli hareket eder)'],
                ]),
                ('sor', 'max="200" ve progress="50" olsaydı çubuğun ne kadarı dolardı?', '50/200 = %25\'i dolar.'),
            ]},
            {'baslik': 'Belirli ve belirsiz ilerleme', 'dk': 5, 'bloklar': [
                ('goster', [
                    f'Yatay ProgressBar\'daki {C("progress")} satırını sil, yerine {C("android:indeterminate=\"true\"")} yaz.',
                    f'Çalıştır.' + SONUC('Yatay çubukta da sürekli kayan bir hareket görünür; dolma oranı yoktur.'),
                ]),
                ('anlat', ['ProgressBar\'larda ilerlemeyi göstermek için determinate yani belirli ve indeterminate yani belirsiz kullanım vardır. İsterseniz belirli, isterseniz belirsiz versiyonunu kullanabilirsiniz.']),
                ('table', ['Tür', 'Ne zaman?', 'Örnek'], [
                    ['Belirli (determinate)', 'İşin ne kadar süreceği biliniyorsa', 'Dosya indirme: %40, %75...'],
                    ['Belirsiz (indeterminate)', 'Ne kadar süreceği bilinmiyorsa', 'Sunucudan cevap beklerken dönen halka'],
                ]),
            ]},
            {'baslik': 'Kapanış ve çıkış bileti', 'dk': 4, 'bloklar': [
                ('anlat', ['Bu iki görünümü de bitirdik; görünümler konusu sona erdi. Bir sonraki dersimizde ViewGroup, yani yerleşimler konusunda görüşmek üzere.']),
                ('cikis', ['CheckBox\'ın işaretli gelmesi için hangi nitelik kullanılır?', 'Tek seçenek seçilebilen görünüm hangisidir?', 'Ne kadar süreceği bilinmeyen işlemlerde ProgressBar hangi nitelikle ayarlanır?'],
                 '1. android:checked="true" · 2. RadioButton · 3. android:indeterminate="true"'),
            ]},
        ]),
    ],
    'tekrar': [
        ('CheckBox ne işe yarar?', 'Kullanıcının seçenekler arasından istediklerini seçmesini sağlar.'),
        ('checked niteliği hangi değerleri alır?', 'true (işaretli) ya da false (işaretsiz).'),
        ('CheckBox ile RadioButton farkı nedir?', 'CheckBox\'ta birden fazla, RadioButton\'da tek seçenek seçilir.'),
        ('ProgressBar ne işe yarar?', 'Yapılan işlemin ilerleme durumunu gösterir.'),
        ('max ve progress niteliklerinin görevi nedir?', 'max en yüksek değeri, progress mevcut ilerlemeyi belirtir.'),
        ('Belirli ve belirsiz ilerleme farkı nedir?', 'Belirlide ilerleme oranı gösterilir; belirsizde (indeterminate) yalnızca işlemin sürdüğü gösterilir.'),
    ],
}
