from ders_uret import U, C, K, KONUM, SONUC
from ortak2 import yeni_proje, HELLO_SIL, INFER, onclick, text_ayarla, ALT_ENTER, ID_NOT, YENI_SURUM_NOT

DERS = {
    'no': 25, 'kisa': 'Sayaçlar ve for Döngüsü',
    'baslik': 'Döngüler 1: Sayaçlar ve for Döngüsü',
    'ozet': 'Sayaç artırma/azaltma yöntemleri (x = x + 1, x += 1, x++); sayaç uygulaması ve for döngüsü ile 0–15 arası çift, tek ve tüm sayıları listeleme.',
    'video': ('Pro88J7We5A', 25), 'sure': 'yaklaşık 2 ders saati',
    'kazanim': ['Bir değişkeni üç farklı yolla artırır/azaltır.', 'Butonla artan/azalan sayaç uygulaması yapar.',
                'for döngüsünün üç bölümünü açıklar.', 'for ile belirli aralıktaki sayıları listeler.'],
    'hazirlik': ['for döngüsü şemasını (başlangıç; koşul; artış) tahtaya çiz.', 'Uygulamaları önceden dene.'],
    'giris': ('Tahtaya 1\'den 1000\'e kadar sayıları yazmanız istense kaç satır yazardınız? Bilgisayara yazdırmak için 1000 satır kod mu gerekir?',
              'Hayır. “1\'den başla, 1000 olana kadar, birer artırarak yaz” diyen tek bir döngü yeter. Bugün for döngüsünü ve onun temeli olan sayaçları öğreneceğiz.'),
    'bolumler': [
        ('Bölüm 1 · Sayaçlar', [
            {'baslik': 'Artırma ve azaltma yöntemleri', 'dk': 6, 'bloklar': [
                ('anlat', ['Döngülere geçmeden önce sayaçlar konusunun iyi anlaşılması gerekiyor. for, while ve do-while döngülerinin hepsinde sıklıkla değişken artırıp azaltacağız.']),
                ('table', ['İşlem', 'Uzun', 'Birleşik atama', 'Kısa'], [
                    ['1 artır', C('x = x + 1'), C('x += 1'), C('x++')],
                    ['1 azalt', C('x = x - 1'), C('x -= 1'), C('x--')],
                    ['5 artır', C('x = x + 5'), C('x += 5'), '—'],
                    ['5 azalt', C('x = x - 5'), C('x -= 5'), '—'],
                ]),
            ]},
            {'baslik': 'Sayaç uygulaması', 'dk': 15, 'bloklar': [
                ('goster', [
                    yeni_proje('SayacOrnek'),
                    HELLO_SIL,
                    f'Bir {U("TextView")}, altına yan yana iki {U("Button")} ekle.',
                    f'Birinci düğme: text {C("ARTIR")}, onClick {C("artir")}. İkinci düğme: text {C("AZALT")}, onClick {C("azalt")}.',
                    INFER,
                    f'{U("MainActivity.java")}\'ya aşağıdaki kodu yaz. ' + ALT_ENTER,
                    'Çalıştır; ARTIR\'a üç kez bas.' + SONUC('1, 2, 3'),
                    'AZALT\'a bas.' + SONUC('2'),
                    f'{C("sayac = sayac + 1;")} satırını {C("sayac = sayac + 3;")} yap ve tekrar dene.' + SONUC('Üçer üçer artar.'),
                ]),
                ('code', 'MainActivity.java', r'''public class MainActivity extends AppCompatActivity {

    TextView nesne1;
    int sayac = 0;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
        nesne1 = findViewById(R.id.textView);
    }

    public void artir(View view) {
        sayac = sayac + 1;      // ya da: sayac += 1;  ya da: sayac++;
        nesne1.setText("" + sayac);
    }

    public void azalt(View view) {
        sayac = sayac - 1;      // ya da: sayac -= 1;  ya da: sayac--;
        nesne1.setText("" + sayac);
    }
}'''),
                ('not', 'Videoda üç yöntem alt alta yazılıyor; üçü birlikte yazılırsa sayaç her basışta 3 artar. Bir tanesini kullanın, diğerlerini yorum satırı yapın. Videoda metot adı “artır” diye Türkçe karakterle yazılıyor; burada ' + C('artir') + ' kullanıyoruz.'),
                ('ek', C('"" + sayac') + ' sayıyı metne çevirmenin kısa yoludur (boş metin + sayı = metin). ' + C('String.valueOf(sayac)') + ' ile aynı işi yapar.'),
                ('guncel', 'Instagram beğeni düğmesi, alışveriş sepetindeki ürün adedi (+ / −), adım sayar uygulamaları birer sayaçtır.'),
            ]},
        ]),
        ('Bölüm 2 · for döngüsü', [
            {'baslik': 'for döngüsünün yapısı', 'dk': 6, 'bloklar': [
                ('code', 'for yapısı', r'''for (başlangıç; koşul; artış) {
    // tekrar edecek komutlar
}

for (int say = 0; say <= 15; say++) {
    // say: 0, 1, 2, ..., 15
}'''),
                ('anlat', ['for belirli bir döngüdür: başlangıç değerimiz, bitiş koşulumuz ve artış miktarımız bellidir. Programda belirli sayıda tekrar edecek kodlar varsa bunları for döngüsünün içine yazarız.',
                           'Parantez içine önce döngü değişkenini, yani sayacı tanımlarız; sonra döngünün nereye kadar süreceğini belirten koşulu; son olarak sayacın artış ya da azalış miktarını yazarız.']),
                ('sor', 'for (int i = 1; i <= 10; i++) döngüsü kaç kez çalışır? for (int i = 0; i < 10; i += 2)?', 'İlki 10 kez (1–10). İkincisi 5 kez (0, 2, 4, 6, 8).'),
            ]},
            {'baslik': 'for ile sayı listeleme uygulaması', 'dk': 20, 'bloklar': [
                ('goster', [
                    yeni_proje('ForOrnekleri'),
                    HELLO_SIL,
                    f'Palette → {U("Text")} → {U("Multiline Text")}\'i ekranın üstüne sürükle (çok satırlı EditText).',
                    f'Altına üç {U("Button")}: text {C("ÇİFT SAYILAR")} / onClick {C("ciftSay")}; {C("TEK SAYILAR")} / {C("tekSay")}; {C("TÜM LİSTE")} / {C("tumSay")}.',
                    INFER,
                    'Aşağıdaki kodu yaz; önce yalnızca ciftSay\'ı yazıp dene, sonra kopyalayıp tekSay ve tumSay\'a çevir.',
                    'Çalıştır: ÇİFT SAYILAR.' + SONUC('0, 2, 4, …, 14 alt alta'),
                    'TEK SAYILAR.' + SONUC('1, 3, …, 15'),
                    'TÜM LİSTE.' + SONUC('0\'dan 15\'e hepsi'),
                ]),
                ('code', 'MainActivity.java', r'''public class MainActivity extends AppCompatActivity {

    EditText nesne1;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
        nesne1 = findViewById(R.id.editTextTextMultiLine);
    }

    public void ciftSay(View view) {
        nesne1.setText("");
        for (int say = 0; say <= 15; say = say + 2) {
            nesne1.setText(nesne1.getText() + "\n" + say);
        }
    }

    public void tekSay(View view) {
        nesne1.setText("");
        for (int say = 1; say <= 15; say = say + 2) {
            nesne1.setText(nesne1.getText() + "\n" + say);
        }
    }

    public void tumSay(View view) {
        nesne1.setText("");
        for (int say = 0; say <= 15; say = say + 1) {
            nesne1.setText(nesne1.getText() + "\n" + say);
        }
    }
}'''),
                ('anlat', ['Döngü her turda kutudaki eski yazıyı alıp sonuna yeni satır ve sayıyı ekliyor. \\n satır atlatır.',
                           'Çift sayılar için 0\'dan, tek sayılar için 1\'den başlatıp ikişer artırıyoruz; tümü için birer artırıyoruz.']),
                ('not', 'Videoda kutu temizlenmediği için düğmelere art arda basınca listeler birbirine ekleniyor. Her metodun başına ' + C('nesne1.setText("");') + ' ekledik. ' + ID_NOT),
                ('sor', 'Çift sayıları ' + C('say % 2 == 0') + ' koşuluyla nasıl bulurduk?', 'Birer artan döngü kurup içinde ' + C('if (say % 2 == 0)') + ' ise yazdırırdık. Mod konusu (Ders 14) ile döngüyü birleştirir.'),
                ('guncel', 'Bir müzik uygulamasının çalma listesindeki şarkıları sırayla göstermesi, galeride fotoğrafların tek tek listelenmesi döngülerle yapılır.'),
            ]},
            {'baslik': 'Kapanış ve çıkış bileti', 'dk': 4, 'bloklar': [
                ('anlat', ['Sayaçlar ve for komutu bu şekilde.']),
                ('cikis', ['x’i 1 artırmanın en kısa yolu nedir?', 'for parantezindeki üç bölüm nedir?', '0’dan 20’ye beşer artan for döngüsünü yazın.'],
                 '1. x++ · 2. Başlangıç; koşul; artış · 3. for (int i = 0; i <= 20; i += 5)'),
            ]},
        ]),
    ],
    'tekrar': [
        ('x = x + 1 ifadesinin diğer iki yazılışı nedir?', 'x += 1 ve x++'),
        ('for neden belirli bir döngüdür?', 'Başlangıcı, bitiş koşulu ve artış miktarı baştan bellidir.'),
        ('"\\n" ne işe yarar?', 'Alt satıra geçirir.'),
        ('1\'den 15\'e tek sayılar için for nasıl yazılır?', 'for (int say = 1; say <= 15; say = say + 2)'),
    ],
}
