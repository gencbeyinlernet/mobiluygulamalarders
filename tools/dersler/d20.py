from ders_uret import U, C, K, KONUM, SONUC
from ortak2 import yeni_proje, HELLO_SIL, INFER, onclick, text_ayarla, ALT_ENTER, ID_NOT, YENI_SURUM_NOT, BOS_GIRIS_SOR

DERS = {
    'no': 20, 'kisa': 'if Örneği: İki Sayı',
    'baslik': 'Karar Yapıları 2: İki Sayıyı Karşılaştırma',
    'ozet': 'Kullanıcının girdiği iki sayıyı üç ayrı if ile karşılaştırıp büyük olanı ya da eşitliği Toast ile gösteren uygulama.',
    'video': ('EnG7B2PUAW8', 20),
    'kazanim': ['İki EditText\'ten sayı alır.', 'Üç durumu (büyük, küçük, eşit) ayrı if\'lerle kontrol eder.',
                'Toast\'ta ' + C('MainActivity.this') + ' kullanımını açıklar.'],
    'hazirlik': ['Ders 19\'daki kodu yanında tut; bu ders onun üzerine kurulur.'],
    'giris': ('Bir yarışma uygulamasında iki oyuncunun puanı karşılaştırılıyor. Kaç farklı sonuç olabilir?',
              'Üç: birinci büyük, ikinci büyük ya da puanlar eşit. Programda bu üç durumu ayrı ayrı kontrol etmeliyiz.'),
    'bolumler': [
        ('Bölüm 1 · Ekran', [
            {'baslik': 'Proje ve ekran tasarımı', 'dk': 10, 'bloklar': [
                ('anlat', ['Bu örnekte kullanıcının girdiği iki sayıyı karşılaştırıp büyük olanı ekrana yazdıracağız.']),
                ('goster', [
                    yeni_proje('IkiSayiKarsilastir'),
                    HELLO_SIL,
                    f'Palette → {U("Text")} → {U("Plain Text")}\'i iki kez sürükle (alt alta). İkisinin de {U("text")}\'indeki {C("Name")}\'i sil.',
                    f'Altına bir {U("Button")} ekle.',
                    text_ayarla('Karşılaştır'),
                    onclick('kontrol'),
                    INFER,
                ]),
                ('not', 'Videoda Infer Constraints en son yapılıyor: “Kısıtlamaları belirtmezsek görünümler sol üstte üst üste biner ve karmaşa olur.”'),
            ]},
        ]),
        ('Bölüm 2 · Kodlama', [
            {'baslik': 'Nesneler ve üç if', 'dk': 18, 'bloklar': [
                ('goster', [
                    f'{U("MainActivity.java")}\'da sınıfın içine {C("EditText nesne1, nesne2;")} yaz.',
                    f'{C("onCreate")} içinde ikisini {C("findViewById")} ile bağla.',
                    f'{C("kontrol")} metodunu yaz; önce iki sayıyı al, sonra üç if\'i yaz.',
                    ALT_ENTER,
                    'Çalıştır: 50 ve 25 → KARŞILAŞTIR.' + SONUC('“Birinci sayı büyük”'),
                    '25 ve 75 → ' + SONUC('“İkinci sayı büyük”'),
                    '75 ve 75 → ' + SONUC('“Sayılar eşit”'),
                ]),
                ('code', 'MainActivity.java', r'''public class MainActivity extends AppCompatActivity {

    EditText nesne1, nesne2;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
        nesne1 = findViewById(R.id.editTextText);
        nesne2 = findViewById(R.id.editTextText2);
    }

    public void kontrol(View view) {
        int sayi1 = Integer.parseInt(nesne1.getText().toString());
        int sayi2 = Integer.parseInt(nesne2.getText().toString());

        if (sayi1 > sayi2) {
            Toast.makeText(MainActivity.this, "Birinci sayı büyük", Toast.LENGTH_LONG).show();
        }
        if (sayi2 > sayi1) {
            Toast.makeText(MainActivity.this, "İkinci sayı büyük", Toast.LENGTH_LONG).show();
        }
        if (sayi1 == sayi2) {
            Toast.makeText(MainActivity.this, "Sayılar eşit", Toast.LENGTH_LONG).show();
        }
    }
}'''),
                ('anlat', ['Butonla ilgili nesne oluşturmamıza gerek yok; butondan bilgi almıyoruz, sadece tıklanınca metot çalışıyor.',
                           'Toast\'ta mesajın gösterileceği yer olarak sadece this ya da MainActivity.this yazabiliriz; ikisi de bu ekranı gösterir.',
                           'Eşitlik kontrolünde tek eşittir değil, çift eşittir kullanıyoruz.']),
                ('not', ID_NOT + ' ' + YENI_SURUM_NOT),
                ('sor', 'Bu üç if\'i yazarken bir durumu unutsaydık (ör. eşitlik) ne olurdu?', 'Eşit sayılar girildiğinde hiçbir mesaj çıkmazdı. Bir sonraki derste else ile “geri kalan her durum”u yakalamayı öğreneceğiz.'),
                BOS_GIRIS_SOR,
            ]},
            {'baslik': 'Kapanış ve çıkış bileti', 'dk': 4, 'bloklar': [
                ('anlat', ['if komutu uygulamamız bu şekilde.']),
                ('cikis', ['İki sayının eşit olup olmadığını hangi operatörle sorarız?', 'Toast\'ta this yerine ne yazılabilir?', 'sayi1 = 3, sayi2 = 3 iken hangi mesaj çıkar?'],
                 '1. == · 2. MainActivity.this · 3. “Sayılar eşit”'),
            ]},
        ]),
    ],
    'tekrar': [
        ('İki sayının karşılaştırılmasında kaç durum vardır?', 'Üç: birinci büyük, ikinci büyük, eşit.'),
        ('Butona neden nesne oluşturmadık?', 'Butondan bilgi almıyoruz; tıklanınca onClick ile metot çalışıyor.'),
        ('MainActivity.this ne anlama gelir?', 'Mesajın bu aktivitede (ekranda) gösterileceğini belirtir.'),
    ],
    'ekler': [('Bonus görev', [
        ('guncel', '<p>Üçüncü bir EditText ekleyin ve üç sayıdan en büyüğünü bulan uygulamayı yazın. İpucu: ' + C('if (sayi1 > sayi2 && sayi1 > sayi3)') + ' — Ders 16\'daki && operatörü.</p>', 'Hızlı bitirenler için'),
    ])],
}
