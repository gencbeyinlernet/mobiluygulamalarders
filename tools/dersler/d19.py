from ders_uret import U, C, K, KONUM, SONUC
from ortak2 import yeni_proje, HELLO_SIL, INFER, onclick, text_ayarla, ALT_ENTER, ID_NOT, YENI_SURUM_NOT, TOAST_ACIKLAMA, BOS_GIRIS_SOR

DERS = {
    'no': 19, 'kisa': 'if Karar Yapısı',
    'baslik': 'Karar Yapıları 1: if Komutu ve Toast',
    'ozet': 'Android Studio Hedgehog arayüzündeki değişiklikler; if komutu ile girilen notun 100\'den büyük olup olmadığını kontrol edip Toast ile ekranda mesaj gösterme.',
    'video': ('fZhVAJ1yMFo', 19),
    'kazanim': ['Yeni Android Studio arayüzünde menülere ve panellere ulaşır.', 'if komutunun yapısını açıklar.',
                'EditText\'ten alınan sayıyı if ile kontrol eder.', 'Toast ile ekranda mesaj gösterir.'],
    'hazirlik': ['Android Studio sürümünü kontrol et (Help → About).', 'Uygulamayı önceden bir kez dene.'],
    'giris': ('e-Okul\'a bir öğretmen yanlışlıkla 110 not girerse ne olmalı?',
              'Sistem kabul etmemeli ve uyarı vermeli. Bunun için program “not 100\'den büyük mü?” diye karar verir. Karar vermeyi sağlayan komut if\'tir.'),
    'bolumler': [
        ('Bölüm 1 · Yeni arayüz', [
            {'baslik': 'Android Studio Hedgehog arayüzü', 'dk': 6, 'bloklar': [
                ('anlat', ['Kasım ayında Android Studio\'nun yeni bir sürümü geldi: Hedgehog, yani kirpi. Karşılama ekranında çok değişiklik yok ama çalışma alanında ve menülerde değişiklikler var.']),
                ('goster', [
                    yeni_proje('KararYap'),
                    f'Sol üstteki {U("☰")} simgesine tıkla.' + KONUM('Ana haritada 1') + SONUC(U('File, Edit, View') + ' gibi menüler alt menü olarak açılır.'),
                    'Sol dikey şeritteki simgeleri göster: ' + U('Build') + ', ' + U('Logcat') + ', ' + U('Problems') + ', ' + U('App Quality Insights') + ', ' + U('Terminal') + ', ' + U('Version Control') + '.' + KONUM('Ana haritada 9'),
                    'Sağdaki emülatör panelinin adının ' + U('Running Devices') + ' olduğunu göster (ana haritada 8).',
                    'Yeşil ▶ (çalıştır) ve böcek (hata ayıkla) simgelerini göster.',
                ]),
                ('anlat', ['Eskiden altta yatay duran paneller artık ekranın solunda dikey olarak yer alıyor. Emülatörün adı Running Devices oldu. Kodlama için MainActivity, ekran tasarımı için activity_main.xml kullanmaya devam ediyoruz.']),
            ]},
        ]),
        ('Bölüm 2 · if komutu', [
            {'baslik': 'if komutunun yapısı', 'dk': 6, 'bloklar': [
                ('code', 'if yapısı', r'''if (koşul) {
    // koşul true ise çalışacak komutlar
}'''),
                ('anlat', ['if, belirli koşullar sağlandığında istediğimiz kodları çalıştırmak için kullandığımız karar verme komutudur.',
                           'else kullanmadan yalnızca if kullandığımızda, koşulun sonucu true ise süslü parantez içindeki komutlar çalışır; false ise hiçbir şey yapılmaz.',
                           'Tek komut varsa süslü parantez kullanmaya gerek yok; iki veya daha fazla komut çalıştırılacaksa mutlaka süslü parantez kullanırız.']),
                ('guncel', 'Telefonun pil seviyesi %20\'nin altına düşünce “Pil zayıf” uyarısı çıkar: <code class="inline">if (pil &lt; 20) { uyarıGöster(); }</code>'),
            ]},
            {'baslik': 'Ekran tasarımı', 'dk': 6, 'bloklar': [
                ('goster', [
                    HELLO_SIL,
                    f'Palette → {U("Text")} → {U("Plain Text")}\'i sürükle; {U("text")}\'teki {C("Name")}\'i sil.',
                    f'Palette → {U("Buttons")} → {U("Button")}\'ı sürükle.',
                    INFER,
                    text_ayarla('Kontrol Et'),
                    onclick('kontrolEt'),
                ]),
            ]},
            {'baslik': 'Kodlama: if ve Toast', 'dk': 15, 'bloklar': [
                ('goster', [
                    f'{U("MainActivity.java")}\'ya geç. Sınıfın içine {C("EditText nesne1;")} ve {C("Button nesne2;")} yaz.',
                    f'{C("onCreate")} içine iki {C("findViewById")} satırını yaz. {C("R.id.")} yazınca çıkan listeden id\'leri seç.',
                    f'Aşağıdaki {C("kontrolEt")} metodunu yaz.',
                    ALT_ENTER,
                    'Yeşil ▶ ile çalıştır. 110 yaz → KONTROL ET.' + SONUC('Ekranın altında “100\'den büyük not olamaz” mesajı çıkar.'),
                    '90 yaz → KONTROL ET.' + SONUC('Hiçbir şey olmaz (koşul false).'),
                    '200 yaz → KONTROL ET.' + SONUC('Mesaj yine çıkar.'),
                ]),
                ('code', 'MainActivity.java', r'''public class MainActivity extends AppCompatActivity {

    EditText nesne1;
    Button nesne2;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
        nesne1 = findViewById(R.id.editTextText);
        nesne2 = findViewById(R.id.button);
    }

    public void kontrolEt(View view) {
        int sayi = Integer.parseInt(nesne1.getText().toString());
        if (sayi > 100) {
            Toast.makeText(this, "100'den büyük not olamaz", Toast.LENGTH_LONG).show();
        }
    }
}''', 'java', (15, 16, 17)),
                TOAST_ACIKLAMA,
                ('anlat', ['Ekrandaki EditText ve Button\'a Java\'dan ulaşmak için bu sınıflardan nesne oluşturup findViewById ile bağlıyoruz.',
                           'Kullanıcının girdiği değeri tam sayıya çevirip sayi değişkenine alıyoruz. if ile 100\'den büyük mü diye soruyoruz; büyükse Toast komutuyla ekranda mesaj gösteriyoruz. İlk defa mobil uygulamanın ekranında mesaj veren bir komut kullandık.']),
                ('not', ID_NOT + ' ' + YENI_SURUM_NOT),
                BOS_GIRIS_SOR,
                ('ek', 'EditText\'e ' + C('android:inputType="number"') + ' verirsen kullanıcı yalnızca rakam girebilir; harf girildiğinde oluşacak çökme önlenir.'),
            ]},
            {'baslik': 'Kapanış ve çıkış bileti', 'dk': 4, 'bloklar': [
                ('anlat', ['if komutuna bu şekilde başladık.']),
                ('cikis', ['if\'in koşulu false olursa ne olur?', 'Toast mesajının görünmesi için sonuna ne yazılmalıdır?', 'Notun negatif olmasını engellemek için hangi koşulu yazarsınız?'],
                 '1. Süslü parantez içindeki komutlar çalışmaz · 2. .show() · 3. if (sayi < 0) { ... }'),
            ]},
        ]),
    ],
    'tekrar': [
        ('if komutu ne işe yarar?', 'Koşul true ise belirtilen komutları çalıştırır.'),
        ('Süslü parantez ne zaman zorunludur?', 'İki veya daha fazla komut çalıştırılacaksa.'),
        ('Toast nedir?', 'Ekranın altında kısa süre görünen mesajdır.'),
        ('LENGTH_LONG ile LENGTH_SHORT farkı nedir?', 'Mesajın ekranda kalma süresi: uzun / kısa.'),
        ('Hedgehog sürümünde File, Edit menüleri nerededir?', 'Sol üstteki ☰ (ana menü) simgesinin içinde.'),
    ],
}
