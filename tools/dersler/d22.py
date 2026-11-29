from ders_uret import U, C, K, KONUM, SONUC
from ortak2 import yeni_proje, HELLO_SIL, INFER, onclick, text_ayarla, ALT_ENTER, ID_NOT, YENI_SURUM_NOT

DERS = {
    'no': 22, 'kisa': 'if-else: Switch Uygulaması',
    'baslik': 'Karar Yapıları 4: Switch (Anahtar) ile if-else Uygulaması',
    'ozet': 'Switch görünümü; isChecked, setVisibility (VISIBLE/GONE), onResume\'da setOnCheckedChangeListener ve if-else ile konum ayarları uygulaması.',
    'video': ('r7Gg7cNllcE', 22), 'sure': 'yaklaşık 2 ders saati',
    'kazanim': ['Switch görünümünü ekler.', 'isChecked ile anahtarın durumunu okur.',
                'setVisibility ile görünümleri gösterir/gizler.', 'Anahtar değiştiği anda kod çalıştırır (setOnCheckedChangeListener).', 'İç içe if-else yazar.'],
    'hazirlik': ['Telefonunda Ayarlar → Konum ekranını göstermeye hazır ol (ana anahtar kapalıyken alt seçenekler pasifleşir).', 'Ders 2\'deki yaşam döngüsünü (onResume) hatırlat.'],
    'giris': ('Telefonunuzda Konum\'u kapatınca, konumu kullanan alt ayarlara ne oluyor?',
              'Alt ayarlar gizlenir ya da pasif olur; çünkü ana anahtar kapalıyken anlamları yoktur. Bugün aynısını yapan bir uygulama yazacağız: ana anahtar açılınca diğer iki anahtar görünecek.'),
    'bolumler': [
        ('Bölüm 1 · Ekran', [
            {'baslik': 'Üç Switch ve bir Button', 'dk': 10, 'bloklar': [
                ('goster', [
                    yeni_proje('SwitchOrnek'),
                    HELLO_SIL,
                    f'Palette → {U("Common")} (ya da {U("Buttons")}) → {U("Switch")}\'i üç kez sürükle: birini ortaya, diğer ikisini altına, sağa yakın ve aynı hizada.',
                    f'Altına bir {U("Button")}. ' + text_ayarla('ONAYLA').replace('Düğmeyi seç; ', ''),
                    onclick('onayla'),
                    f'Switch\'lerin {U("text")}\'lerini sırayla yap: {C("Konum servisleri")}, {C("Konum gönder")}, {C("Konum al")}. (Attributes arama kutusuna {C("text")} yazınca hemen bulunur.)',
                    INFER,
                ]),
                ('not', 'Yeni sürümlerde Palette\'teki Switch kodda ' + C('<Switch>') + ' ya da ' + C('SwitchCompat') + ' / ' + C('MaterialSwitch') + ' olarak eklenebilir; Android Studio ' + C('<Switch>') + ' için sarı uyarı verebilir. Bu derste ' + C('<Switch>') + ' kullanıyoruz; uyarı uygulamanın çalışmasını engellemez.'),
            ]},
        ]),
        ('Bölüm 2 · Kodlama', [
            {'baslik': 'onCreate: açılışta gizle/göster', 'dk': 12, 'bloklar': [
                ('goster', [
                    f'{U("MainActivity.java")}: sınıfın içine {C("Switch nesne1, nesne2, nesne3;")} yaz.',
                    f'{C("onCreate")}\'te üçünü {C("findViewById")} ile bağla ({C("R.id.switch1")}, {C("switch2")}, {C("switch3")}).',
                    'Aşağıdaki if-else bloğunu yaz.',
                    ALT_ENTER,
                    'Çalıştır.' + SONUC('“Konum servisleri” kapalı; diğer iki anahtar görünmüyor.'),
                ]),
                ('anlat', ['Butondan bilgi almayacağımız için ona nesne oluşturmuyoruz; tıklanınca onayla metodu çalışacak.',
                           'isChecked anahtarın açık olup olmadığını verir. Açıksa setVisibility ile diğer ikisini görünür (VISIBLE), kapalıysa görünmez (GONE) yapıyoruz.']),
            ]},
            {'baslik': 'onResume: anahtar değişince çalışan kod', 'dk': 12, 'bloklar': [
                ('goster', [
                    f'{C("onCreate")}\'in altına {C("onResume")} metodunu yaz. İpucu: {K("Ctrl", "O")} → {U("onResume")} seç.',
                    f'İçine {C("nesne1.setOnCheckedChangeListener(new")} yazmaya başla; öneriden {U("CompoundButton.OnCheckedChangeListener")}\'ı seç.' + SONUC(C('onCheckedChanged') + ' metodu otomatik oluşur.'),
                    'onCreate\'teki if-else bloğunu kopyalayıp ' + C('onCheckedChanged') + '\'in içine yapıştır.',
                    'Çalıştır. Konum servislerini aç.' + SONUC('Diğer iki anahtar görünür.') + ' Kapat.' + SONUC('Gizlenir.'),
                ]),
                ('anlat', ['onResume, aktivite yaşam döngüsünde Sürdürüldü durumunda çalışan metottur. Override ile bu metodu kendimize göre yeniden yazıyoruz.',
                           'setOnCheckedChangeListener bir olay dinleyicisidir: birinci anahtar her değiştiğinde içindeki kod çalışır.']),
                ('sor', 'onCreate\'teki if-else uygulama açılırken bir kez çalışıyor. Kullanıcı anahtarı sonradan değiştirince neden yetmiyor?', 'onCreate yalnızca ekran oluşturulurken çalışır. Sonraki değişiklikleri yakalamak için olay dinleyicisi (listener) gerekir.'),
            ]},
            {'baslik': 'onayla: iç içe if-else', 'dk': 15, 'bloklar': [
                ('goster', [
                    f'{C("onayla")} metodunu yaz. {C("!")} işaretinin “değil” anlamına geldiğini hatırlat.',
                    'Çalıştır ve tablodaki dört durumu sırayla dene.',
                ]),
                ('code', 'MainActivity.java', r'''public class MainActivity extends AppCompatActivity {

    Switch nesne1, nesne2, nesne3;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
        nesne1 = findViewById(R.id.switch1);
        nesne2 = findViewById(R.id.switch2);
        nesne3 = findViewById(R.id.switch3);

        if (nesne1.isChecked()) {
            nesne2.setVisibility(View.VISIBLE);
            nesne3.setVisibility(View.VISIBLE);
        } else {
            nesne2.setVisibility(View.GONE);
            nesne3.setVisibility(View.GONE);
        }
    }

    @Override
    protected void onResume() {
        super.onResume();
        nesne1.setOnCheckedChangeListener(new CompoundButton.OnCheckedChangeListener() {
            @Override
            public void onCheckedChanged(CompoundButton buttonView, boolean isChecked) {
                if (nesne1.isChecked()) {
                    nesne2.setVisibility(View.VISIBLE);
                    nesne3.setVisibility(View.VISIBLE);
                } else {
                    nesne2.setVisibility(View.GONE);
                    nesne3.setVisibility(View.GONE);
                }
            }
        });
    }

    public void onayla(View view) {
        if (!nesne1.isChecked()) {
            Toast.makeText(this, "Konum servisleri kapalı", Toast.LENGTH_LONG).show();
        } else {
            if (nesne2.isChecked() == true && nesne3.isChecked() == true) {
                Toast.makeText(this, "Konum gönder ve konum al açık", Toast.LENGTH_LONG).show();
            }
            if (nesne2.isChecked() == true && nesne3.isChecked() == false) {
                Toast.makeText(this, "Konum gönder açık, konum al kapalı", Toast.LENGTH_LONG).show();
            }
            if (nesne2.isChecked() == false && nesne3.isChecked() == false) {
                Toast.makeText(this, "Konum gönder ve konum al kapalı", Toast.LENGTH_LONG).show();
            }
            if (nesne2.isChecked() == false && nesne3.isChecked() == true) {
                Toast.makeText(this, "Konum gönder kapalı, konum al açık", Toast.LENGTH_LONG).show();
            }
        }
    }
}'''),
                ('table', ['Konum servisleri', 'Konum gönder', 'Konum al', 'Mesaj'], [
                    ['Kapalı', '—', '—', 'Konum servisleri kapalı'],
                    ['Açık', 'Açık', 'Açık', 'Konum gönder ve konum al açık'],
                    ['Açık', 'Açık', 'Kapalı', 'Konum gönder açık, konum al kapalı'],
                    ['Açık', 'Kapalı', 'Kapalı', 'Konum gönder ve konum al kapalı'],
                    ['Açık', 'Kapalı', 'Açık', 'Konum gönder kapalı, konum al açık'],
                ]),
                ('not', 'Videoda mesajlarda “gönder” ile “al” önce ters yazılıyor, sonra düzeltiliyor. Buradaki kod düzeltilmiş hâlidir: nesne2 = Konum gönder, nesne3 = Konum al. ' + YENI_SURUM_NOT),
                ('ek', C('View.GONE') + ' görünümü tamamen kaldırır (yer de kaplamaz); ' + C('View.INVISIBLE') + ' görünmez yapar ama yeri boş kalır. Sınıfta ikisini de deneyip farkı göster.'),
                ('sor', 'nesne2.isChecked() == true yerine kısaca ne yazabiliriz?', 'Sadece ' + C('nesne2.isChecked()') + '. false kontrolü için de ' + C('!nesne2.isChecked()') + '. isChecked zaten true/false döndürür.'),
            ]},
            {'baslik': 'Kapanış ve çıkış bileti', 'dk': 4, 'bloklar': [
                ('anlat', ['if-else\'leri kullanarak bir uygulama yapmış olduk.']),
                ('cikis', ['Switch\'in açık olup olmadığını hangi metot verir?', 'Bir görünümü tamamen gizlemek için hangi değer kullanılır?', 'Anahtar değiştiği anda kod çalıştırmak için hangi dinleyici eklenir?'],
                 '1. isChecked() · 2. View.GONE · 3. setOnCheckedChangeListener'),
            ]},
        ]),
    ],
    'tekrar': [
        ('isChecked ne döndürür?', 'Anahtar açıksa true, kapalıysa false.'),
        ('VISIBLE, GONE ve INVISIBLE farkı nedir?', 'VISIBLE görünür; GONE tamamen kaldırır; INVISIBLE görünmez ama yeri kalır.'),
        ('onResume yaşam döngüsünde hangi duruma karşılık gelir?', 'Sürdürüldü (Resumed).'),
        ('!nesne1.isChecked() ne anlama gelir?', 'Birinci anahtar açık değilse (kapalıysa).'),
    ],
}
