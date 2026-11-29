from ders_uret import U, C, K, KONUM, SONUC
from ortak2 import yeni_proje, HELLO_SIL, INFER, onclick, text_ayarla, ALT_ENTER, ID_NOT, YENI_SURUM_NOT

DERS = {
    'no': 18, 'kisa': 'Breakpoint ile Hata Ayıklama',
    'baslik': 'Hata Ayıklama 2: Uygulamada Log ve Breakpoint',
    'ozet': 'Girilen sayıya 2 ekleyen bir uygulama; findViewById, getText, Integer.parseInt, setText; adım adım Log mesajları ve breakpoint (kesme noktası) ile Debug.',
    'video': ('BLytveDznvs', 18), 'sure': 'yaklaşık 2 ders saati',
    'kazanim': ['EditText\'ten değer alıp TextView\'e sonuç yazar.', 'findViewById ile görünüme Java\'dan ulaşır.',
                'Kodun adımlarını Log mesajlarıyla izler.', 'Breakpoint koyup uygulamayı Debug modunda adım adım çalıştırır.'],
    'hazirlik': ['Uygulamayı ders öncesi bir kez kendin yaz ve çalıştır.', 'Debug (böcek) düğmesinin yerini bul: yeşil ▶\'in yanında.'],
    'giris': ('Bir araba arıza yaptığında usta motoru çalıştırıp parça parça dinler. Bir uygulama yanlış çalışınca yazılımcı ne yapar?',
              'Kodu adım adım çalıştırıp her adımda değişkenlerin değerine bakar. Bunun için uygulamayı istediğimiz satırda durduran kesme noktası (breakpoint) kullanılır. Bugün deneyeceğiz.'),
    'bolumler': [
        ('Bölüm 1 · Uygulama ekranı', [
            {'baslik': 'Proje ve ekran tasarımı', 'dk': 10, 'bloklar': [
                ('anlat', ['İleri düzey hata ayıklama için temel bir işlevi olan basit bir uygulama geliştireceğiz. Ekranda bir EditText, bir Button ve bir TextView olacak. EditText\'e girdiğimiz sayıya butona tıklayınca 2 ekleyip TextView\'de göstereceğiz.']),
                ('goster', [
                    yeni_proje('HataAyiklama'),
                    HELLO_SIL,
                    f'Palette → {U("Text")} → {U("Plain Text")}\'i üste sürükle. Attributes\'ta {U("text")} kutusundaki {C("Name")}\'i sil.',
                    f'Altına {U("Button")}, onun altına {U("TextView")} sürükle.',
                    INFER,
                    text_ayarla('İşlem Yap'),
                    onclick('islemYap'),
                    f'{U("Split")}\'e geç; üç görünümün {C("android:id")} değerlerini tahtaya yaz.',
                ]),
                ('anlat', ['Görünümlerle ilgili en önemli hususlardan biri id\'lerdir. Kodlamada görünümlere ulaşmak için bu id\'leri kullanacağız.']),
                ('not', ID_NOT),
            ]},
        ]),
        ('Bölüm 2 · Kodlama ve log', [
            {'baslik': 'TAG sabiti ve onCreate', 'dk': 6, 'bloklar': [
                ('goster', [
                    f'{U("MainActivity.java")}\'ya geç.',
                    f'Sınıfın içine, {C("onCreate")}\'in üstüne: {C("private static final String TAG = \"Etiket\";")}',
                    f'{C("onCreate")} içine, {C("setContentView")}\'dan sonra: {C("Log.d(TAG, \"Hata ayıklama\");")}',
                    ALT_ENTER,
                ]),
                ('anlat', ['Etiketi bir sabite alıyoruz; böylece bütün loglarda aynı etiketi kullanabiliriz. private, yalnızca bu sınıftan ulaşılabilir demek. final sabit olduğunu belirtir; sabitleri büyük harfle yazıyoruz.',
                           'onCreate, uygulama oluşturulurken ilk çalışan metottur.']),
            ]},
            {'baslik': 'islemYap metodu', 'dk': 15, 'bloklar': [
                ('goster', [
                    f'{C("onCreate")}\'in kapanış {C("}")}\'ından sonra aşağıdaki {C("islemYap")} metodunu yaz.',
                    ALT_ENTER,
                    'Yeşil ▶ ile çalıştır. Kutuya 2 yaz → İŞLEM YAP.' + SONUC('TextView\'de 4 yazar.'),
                    '10 yaz → İŞLEM YAP.' + SONUC('12 yazar.'),
                    f'Logcat\'te filtre: {C("tag:Etiket")}.' + SONUC('Her adımın mesajı sırayla görünür.'),
                ]),
                ('code', 'MainActivity.java', r'''public class MainActivity extends AppCompatActivity {

    private static final String TAG = "Etiket";

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
        Log.d(TAG, "Hata ayıklama");
    }

    public void islemYap(View view) {
        Log.i(TAG, "Düğmeye tıklandı");

        EditText duzenle = findViewById(R.id.editTextText);
        TextView metin = findViewById(R.id.textView);
        Log.i(TAG, "EditText ve TextView tanımlandı");

        String s1 = duzenle.getText().toString();
        Log.i(TAG, "EditText metni alındı");

        int sayi1 = Integer.parseInt(s1);
        Log.i(TAG, "Yazı sayıya çevrildi");

        sayi1 = sayi1 + 2;
        Log.i(TAG, "Sayıya 2 eklendi");

        metin.setText(String.valueOf(sayi1));
    }
}'''),
                ('table', ['Kod', 'Anlamı'], [
                    [C('findViewById(R.id.textView)'), 'Ekrandaki görünümü id\'si ile bulup Java\'daki nesneye bağlar.'],
                    [C('duzenle.getText().toString()'), 'EditText\'e yazılan metni alır, String\'e çevirir.'],
                    [C('Integer.parseInt(s1)'), 'Metni (“10”) tam sayıya (10) çevirir.'],
                    [C('String.valueOf(sayi1)'), 'Sayıyı metne çevirir.'],
                    [C('metin.setText(...)'), 'TextView\'in yazısını değiştirir.'],
                ]),
                ('anlat', ['Ekrandaki tüm görünümler birer sınıftır. EditText\'ten bilgi alıp TextView\'e bilgi göndermek için bu sınıflardan nesneler oluşturuyoruz ve findViewById ile ekrandaki görünümlere bağlıyoruz.',
                           'EditText\'teki değer metindir; üzerine 2 ekleyebilmek için önce sayıya çeviriyoruz. TextView\'e yazarken de tekrar metne çeviriyoruz.']),
                ('not', YENI_SURUM_NOT),
                ('sor', '“10” + 2 ile 10 + 2 aynı sonucu verir mi?', 'Hayır. “10” + 2 metin birleştirir ve “102” olur; 10 + 2 ise 12\'dir. Bu yüzden parseInt ile önce sayıya çeviriyoruz.'),
            ]},
        ]),
        ('Bölüm 3 · Breakpoint ile adım adım çalıştırma', [
            {'baslik': 'Kesme noktası koyma ve Debug', 'dk': 15, 'bloklar': [
                ('goster', [
                    f'{C("Log.i(TAG, \"Yazı sayıya çevrildi\");")} satırının numarasının hemen soluna (boş şeride) tıkla.' + SONUC('Satır numarasının yanında kırmızı bir nokta çıkar, satır kırmızıya boyanır.'),
                    f'Üst çubukta yeşil ▶\'in yanındaki böcek simgesine ({U("Debug \'app\'")}) tıkla. Kısayol: {K("Shift", "F9")}.' + SONUC('Uygulama hata ayıklama modunda açılır.'),
                    'Emülatörde kutuya 12 yaz → İŞLEM YAP.' + SONUC('Uygulama donar; Android Studio kırmızı noktalı satırda durur, alta ' + U('Debug') + ' paneli açılır.'),
                    f'{U("Debug")} panelindeki {U("Variables")} bölümünde {C("s1 = \"12\"")} ve {C("sayi1 = 12")} değerlerini göster.',
                    f'{U("Step Over")} ({K("F8")}) ile bir satır ilerle; {C("sayi1")}\'in 14 olduğu satıra kadar ilerle.' + SONUC('Variables\'ta sayi1 = 14 görünür.'),
                    f'{U("Resume Program")} ({K("F9")}) ile devam et.' + SONUC('Emülatörde 14 yazar.'),
                    'Kırmızı noktaya tekrar tıklayarak kesme noktasını kaldır.',
                ]),
                ('anlat', ['Uygulamamızla ilgili bir problem varsa satıra bir kırmızı nokta, yani kesme noktası (breakpoint) ekleyip Debug ile çalıştırırız. Uygulama o satıra kadar çalışır ve durur.',
                           'İstersek çalışmaya devam edebilir, satır satır ilerleyip her adımda değişkenlerin değerlerini görebiliriz. Kesme noktasını tıklayarak kaldırabiliriz.']),
                ('table', ['Düğme', 'Kısayol', 'Ne yapar?'], [
                    ['Debug \'app\' (böcek)', K('Shift', 'F9'), 'Uygulamayı hata ayıklama modunda başlatır'],
                    ['Step Over', K('F8'), 'Bir sonraki satıra geçer'],
                    ['Resume Program', K('F9'), 'Bir sonraki kesme noktasına kadar çalışmaya devam eder'],
                    ['Stop', K('Ctrl', 'F2'), 'Hata ayıklamayı durdurur'],
                ]),
                ('guncel', 'Futboldaki VAR gibi: maçı (programı) istediğin anda durdurup kare kare (satır satır) izler, ne olduğuna bakarsın.'),
                ('sor', 'Program durduğunda değişkenlerin değerini görmek, Log yazdırmaktan neden daha pratik olabilir?', 'Her değişken için ayrı Log satırı yazmaya gerek kalmaz; o anda tüm değişkenlerin değerleri tek ekranda görünür.'),
            ]},
            {'baslik': 'Kapanış ve çıkış bileti', 'dk': 4, 'bloklar': [
                ('anlat', ['Log mesajlarıyla ve kesme noktasıyla hata ayıklama işlemlerini yapmış olduk.']),
                ('cikis', ['Ekrandaki bir görünüme Java\'dan hangi metotla ulaşırız?', 'Metni tam sayıya çeviren kod nedir?', 'Debug modunda bir satır ilerlemenin kısayolu nedir?'],
                 '1. findViewById · 2. Integer.parseInt() · 3. F8 (Step Over)'),
            ]},
        ]),
    ],
    'tekrar': [
        ('findViewById ne işe yarar?', 'Ekrandaki görünümü id\'si ile bulup Java nesnesine bağlar.'),
        ('getText().toString() ne yapar?', 'EditText\'teki metni String olarak alır.'),
        ('TextView\'e sayı yazarken neden String.valueOf kullanılır?', 'setText metin bekler; sayı metne çevrilir.'),
        ('Breakpoint nedir?', 'Uygulamanın Debug modunda duracağı satırı belirleyen kesme noktası.'),
        ('Debug modunda değişkenlerin değeri nerede görünür?', 'Debug panelindeki Variables bölümünde.'),
    ],
}
