from ders_uret import U, C, K, KONUM, SONUC
from ortak2 import yeni_proje, HELLO_SIL, INFER, onclick, text_ayarla, ALT_ENTER, ID_NOT, YENI_SURUM_NOT

DERS = {
    'no': 21, 'kisa': 'if-else: Giriş Ekranı',
    'baslik': 'Karar Yapıları 3: if-else ile Giriş (Login) Ekranı',
    'ozet': 'if-else yapısı; kullanıcı adı ve şifre kontrolü yapan giriş ekranı, String karşılaştırmada equals kullanımı.',
    'video': ('p9MP4D5xtUA', 21),
    'kazanim': ['if-else yapısını açıklar.', 'Password kutusu ve hint kullanır.',
                'String değerleri equals ile karşılaştırır.', '&& ile iki koşulu birlikte kontrol eder.'],
    'hazirlik': ['Ders 16\'daki && konusunu hatırlat.', 'Uygulamayı önceden bir kez dene; kullanıcı adındaki büyük/küçük harf ve boşluğa dikkat et.'],
    'giris': ('Instagram\'a yanlış şifreyle girmeye çalışınca ne olur? Doğru şifreyle?',
              'Yanlışsa “şifre hatalı” uyarısı, doğruysa ana sayfa gelir. Her zaman iki sonuçtan biri olur: if (doğruysa) ... else (değilse) ... Bugün basit bir giriş ekranı yapacağız.'),
    'bolumler': [
        ('Bölüm 1 · if-else', [
            {'baslik': 'if ile if-else farkı', 'dk': 6, 'bloklar': [
                ('code', 'if-else yapısı', r'''if (koşul) {
    // koşul true ise çalışır
} else {
    // koşul false ise çalışır
}'''),
                ('anlat', ['Önceki derslerimizde yalnızca if kullandık. Koşul true ise süslü parantez içindeki komutlar çalışıyor, değilse hiçbir şey yapılmıyordu.',
                           'else eklediğimizde if iki durumlu oluyor: koşul true ise if bloğu, false ise else bloğu çalışır.']),
                ('guncel', 'Bankamatik: şifre doğruysa (if) menüyü göster, değilse (else) “Şifre hatalı” yaz. Her durumda bir tepki verilir.'),
            ]},
        ]),
        ('Bölüm 2 · Giriş ekranı', [
            {'baslik': 'Ekran tasarımı', 'dk': 10, 'bloklar': [
                ('goster', [
                    yeni_proje('LoginEkran'),
                    HELLO_SIL,
                    f'Palette → {U("Text")} → {U("Plain Text")}\'i sürükle; {U("text")}\'teki {C("Name")}\'i sil; {U("hint")}: {C("Kullanıcı adını giriniz")}.',
                    f'Palette → {U("Text")} → {U("Password")}\'ü altına sürükle; {U("hint")}: {C("Şifrenizi giriniz")}.' + SONUC('Bu kutuya yazılanlar nokta olarak görünecek (inputType textPassword).'),
                    f'Altına {U("Button")}: ' + text_ayarla('Kontrol Et').replace('Düğmeyi seç; ', ''),
                    onclick('kontrol'),
                    INFER,
                ]),
            ]},
            {'baslik': 'Kodlama: equals ve if-else', 'dk': 18, 'bloklar': [
                ('goster', [
                    f'{U("MainActivity.java")}: {C("EditText nesne1, nesne2;")} ve iki {C("final String")} sabitini yaz.',
                    f'{C("onCreate")}\'te nesneleri bağla (ikincisi Password kutusunun id\'si).',
                    f'{C("kontrol")} metodunu yaz.',
                    ALT_ENTER,
                    'Çalıştır. Rastgele bir ad ve 34 yaz → KONTROL ET.' + SONUC('“Kullanıcı girişi başarısız”'),
                    f'{C("İbrahim Bilgin")} ve {C("1234")} yaz → KONTROL ET.' + SONUC('“Kullanıcı girişi başarılı”'),
                ]),
                ('code', 'MainActivity.java', r'''public class MainActivity extends AppCompatActivity {

    EditText nesne1, nesne2;
    final String kullaniciAdi = "İbrahim Bilgin";
    final String sifre = "1234";

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
        nesne1 = findViewById(R.id.editTextText);
        nesne2 = findViewById(R.id.editTextTextPassword);
    }

    public void kontrol(View view) {
        String kullaniciGiris = nesne1.getText().toString();
        String sifreGiris = nesne2.getText().toString();

        if (kullaniciAdi.equals(kullaniciGiris) && sifre.equals(sifreGiris)) {
            Toast.makeText(this, "Kullanıcı girişi başarılı", Toast.LENGTH_LONG).show();
        } else {
            Toast.makeText(this, "Kullanıcı girişi başarısız", Toast.LENGTH_LONG).show();
        }
    }
}''', 'java', (18, 19, 20, 21, 22)),
                ('anlat', ['Kullanıcı adı ve şifre metin olduğu için sayıya çevirmiyoruz; ikisi de String.',
                           'Önceki derste sayıları çift eşittir ile karşılaştırmıştık. Ama String karşılaştırmada çift eşittir kullanmıyoruz; onun yerine equals metodunu kullanıyoruz.',
                           'Kullanıcı adı eşitse ve şifre eşitse giriş başarılı; değilse, yani else bloğunda, giriş başarısız mesajı veriyoruz.']),
                ('not', 'Kullanıcı adındaki büyük-küçük harfe ve boşluğa dikkat: ' + C('ibrahim bilgin') + ' yazılırsa giriş başarısız olur. ' + ID_NOT),
                ('sor', 'Gerçek uygulamalarda şifre neden bu şekilde kodun içine yazılmaz?', 'Kod incelenirse şifre görülür. Gerçek uygulamalar şifreleri sunucuda, şifrelenmiş (karma/hash) olarak saklar ve kontrolü orada yapar.'),
                ('ek', 'Büyük-küçük harf farkını önemsemeden karşılaştırmak için ' + C('equalsIgnoreCase') + ' kullanılabilir (kullanıcı adı için uygundur, şifre için değil).'),
            ]},
            {'baslik': 'Kapanış ve çıkış bileti', 'dk': 4, 'bloklar': [
                ('anlat', ['if-else komutunun kullanımı bu şekilde.']),
                ('cikis', ['else bloğu ne zaman çalışır?', 'İki String\'i karşılaştırmak için ne kullanılır?', 'Şifre kutusu Palette\'te hangi adla bulunur?'],
                 '1. if koşulu false olduğunda · 2. equals · 3. Password'),
            ]},
        ]),
    ],
    'tekrar': [
        ('if-else yapısı kaç durumludur?', 'İki: koşul true ise if bloğu, false ise else bloğu çalışır.'),
        ('String karşılaştırmada neden == yerine equals kullanılır?', 'equals metinlerin içeriğini karşılaştırır; == String için güvenilir sonuç vermez.'),
        ('Giriş kontrolünde neden && kullandık?', 'Kullanıcı adı ve şifrenin ikisinin de doğru olması gerekir.'),
        ('Password kutusunun inputType değeri nedir?', 'textPassword'),
    ],
    'ekler': [('Bonus görev', [
        ('guncel', '<p>Yanlış girişlerde hangi bilginin hatalı olduğunu söyleyin: kullanıcı adı doğru ama şifre yanlışsa “Şifre hatalı”, kullanıcı adı yanlışsa “Kullanıcı bulunamadı”. İpucu: else içinde bir if daha.</p>', 'Hızlı bitirenler için'),
    ])],
}
