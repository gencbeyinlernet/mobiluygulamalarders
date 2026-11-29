from ders_uret import U, C, K, KONUM, SONUC
from ortak import SINIF_OLUSTUR, SUNUM, MAIN_YAZ, CALISTIR, CALISTIR_NOT

DERS = {
    'no': 13, 'kisa': 'Ondalık Veri Tipleri',
    'baslik': 'Ondalık Veri Tipleri ve İsimlendirme Kuralları',
    'ozet': 'float ve double farkı, değişken isimlendirme kuralları ve camelCase, PascalCase, SCREAMING_SNAKE_CASE gösterimleri.',
    'video': ('kRZhRFWh5TM', 13),
    'kazanim': ['float ve double değişken tanımlar.', 'float ile double arasındaki hassasiyet farkını açıklar.',
                'Değişken isimlendirme kurallarını uygular.', 'camelCase, PascalCase ve SCREAMING_SNAKE_CASE gösterimlerini ayırt eder.'],
    'hazirlik': ['Ders 12\'deki gibi bir Java sınıfı çalıştırabildiğini kontrol et.', 'İsimlendirme örneklerini tahtaya yazmak için hazırla.'],
    'giris': ('Hesap makinesinde 1 ÷ 3 yapınca ekranda kaç basamak görünüyor? Bilgisayar sonsuz basamağı saklayabilir mi?',
              '0,333333... sonsuza gider ama hiçbir cihaz sonsuz basamak saklayamaz; belli bir basamakta keser. Java\'da kaç basamak saklanacağını float ve double belirler.'),
    'bolumler': [
        ('Bölüm 1 · float ve double', [
            {'baslik': 'Tekrar ve yeni sınıf', 'dk': 5, 'bloklar': [
                ('anlat', ['Bir önceki dersimizde tam sayı veri tiplerinden bahsetmiştik: byte, short, int, long ve char. Ondalıklı veri tiplerinde ise iki tip kullanıyoruz: float ve double. Farkları hafızada kapladıkları alan.']),
                ('goster', SINIF_OLUSTUR[1:] + MAIN_YAZ[:1]),
                ('ek', SUNUM, 'İpucu'),
            ]},
            {'baslik': 'float ve double ile 1/3', 'dk': 10, 'bloklar': [
                ('goster', [
                    f'{C("float ondalik1 = 1f / 3f;")} yaz.',
                    f'{C("double ondalik2 = 1d / 3d;")} yaz.',
                    f'İki {C("sout")} ile sonuçları yazdır (koddaki gibi).',
                    'Kod satırının solundaki yeşil ' + U('▶') + ' ile çalıştır.' + SONUC('float sonucunda daha az, double sonucunda daha çok ondalık basamak görünür.'),
                ]),
                ('code', 'Ondalik.java', r'''public class Ondalik {
    public static void main(String[] args) {
        float ondalik1 = 1f / 3f;
        double ondalik2 = 1d / 3d;

        System.out.println("Float 1/3 = " + ondalik1);
        System.out.println("Double 1/3 = " + ondalik2);
    }
}'''),
                ('code', 'Çıktı', 'Float 1/3 = 0.33333334\nDouble 1/3 = 0.3333333333333333', 'text'),
                ('anlat', ['Sayıların sonundaki f float olduğunu, d double olduğunu belirtir.',
                           'float\'ın ondalıklı kısmı daha az, double\'ın daha fazladır. Çok hassas hesaplarda double, daha az hassas hesaplarda float kullanabiliriz. float hafızada 4 bayt, double 8 bayt yer kaplar.']),
                ('table', ['Tip', 'Hafıza', 'Yaklaşık hassasiyet', 'Yazılışı'], [
                    [C('float'), '4 bayt', '~7 basamak', C('3.14f')],
                    [C('double'), '8 bayt', '~15–16 basamak', C('3.14') + ' ya da ' + C('3.14d')],
                ]),
                ('sor', '1 / 3 yazsaydık (f ya da d olmadan) sonuç ne olurdu?', '0 olurdu. İki tam sayı bölününce sonuç da tam sayı olur ve ondalık kısım atılır. Bu yüzden en az birinin ondalıklı olduğunu belirtmeliyiz.'),
                ('guncel', 'Banka uygulamasında para, GPS uygulamasında enlem-boylam (ör. 41.0082, 28.9784) gibi hassas değerler double ile tutulur. Konumda küçük bir hata yüzlerce metre fark eder.'),
            ]},
        ]),
        ('Bölüm 2 · İsimlendirme', [
            {'baslik': 'İsimlendirme kuralları', 'dk': 8, 'bloklar': [
                ('goster', [
                    f'Sırayla yaz ve hangilerinin kırmızı çizildiğini göster: {C("int 1sayi;")} (hata), {C("int sayi1;")}, {C("short sa1y;")}, {C("long sayi;")}.',
                    f'{C("String isim soyisim;")} yaz (hata); sonra {C("String isim_soyisim;")} yap.',
                    f'{C("int if;")} ve {C("int for;")} yaz (hata).',
                    f'{C("int sayi; int Sayi; int SAYI;")} yaz: üçü de geçerli ve birbirinden farklı.',
                ]),
                ('anlat', ['Değişken adı sayıyla başlayamaz ama sayı içerebilir. Boşluk kullanılamaz; yerine alt çizgi kullanılabilir. Java\'ya özel olarak dolar işareti de kullanılabilir.',
                           'Java büyük-küçük harf duyarlıdır: sayi, Sayi ve SAYI üç farklı değişkendir. if, for gibi Java\'nın ayrılmış kelimeleri değişken adı olamaz. Türkçe karakter kullanmamaya çalışalım.']),
                ('sor', 'sayi ve Sayi aynı değişken midir?', 'Hayır. Java büyük-küçük harf duyarlıdır; ikisi farklı değişkendir.'),
            ]},
            {'baslik': 'Gösterimler (notasyonlar)', 'dk': 8, 'bloklar': [
                ('table', ['Gösterim', 'Kural', 'Örnek'], [
                    ['camelCase (deve)', 'İlk kelime küçük, sonraki kelimelerin ilk harfi büyük', C('piSayisi') + ', ' + C('ucgeninDikKenari')],
                    ['PascalCase', 'Tüm kelimelerin ilk harfi büyük', C('PiSayisi') + ', ' + C('UcgeninDikKenari')],
                    ['SCREAMING_SNAKE_CASE', 'Tümü büyük harf, kelimeler arası alt çizgi', C('PI_SAYISI') + ', ' + C('UCGENIN_DIK_KENARI')],
                ]),
                ('code', 'Gösterim örnekleri', r'''double piSayisi;            // camelCase
float ucgeninDikKenari;     // camelCase
double PiSayisi;            // PascalCase
float UcgeninDikKenari;     // PascalCase
double PI_SAYISI;           // SCREAMING_SNAKE_CASE
float UCGENIN_DIK_KENARI;   // SCREAMING_SNAKE_CASE'''),
                ('ek', 'Java\'daki yaygın kullanım: değişken ve metot adları <strong>camelCase</strong> (' + C('ogrenciNotu') + ', ' + C('islemYap') + '), sınıf adları <strong>PascalCase</strong> (' + C('MainActivity') + '), sabitler <strong>SCREAMING_SNAKE_CASE</strong> (' + C('MAX_NOT') + ').'),
                ('guncel', 'Ders 8\'de yazdığımız ' + C('islemYap') + ' metodu camelCase\'tir; ' + C('MainActivity') + ' sınıfı PascalCase\'tir. Öğrencilere MainActivity.java\'yı açıp örnekleri buldur.'),
                ('sor', '“öğrencinin doğum yılı” için camelCase bir değişken adı yazın.', C('ogrencininDogumYili')),
            ]},
            {'baslik': 'Kapanış ve çıkış bileti', 'dk': 4, 'bloklar': [
                ('anlat', ['Özetle: değişkenler sayıyla başlamaz, boşluk içermez, $ ve alt çizgi dışında özel karakter içermez, Türkçe karakter ve Java\'nın özel kelimeleri kullanılmaz. Ondalıklı veri tipleri ve isimlendirme kurallarımız bu şekilde.']),
                ('cikis', ['Daha hassas ondalıklı veri tipi hangisidir?', 'float bir sayının sonuna hangi harf yazılır?', '“toplam puan” için PascalCase bir ad yazın.'],
                 '1. double · 2. f · 3. ToplamPuan'),
            ]},
        ]),
    ],
    'tekrar': [
        ('Ondalıklı veri tipleri nelerdir?', 'float ve double.'),
        ('float ve double hafızada kaç bayt kaplar?', 'float 4, double 8 bayt.'),
        ('1/3 işlemi int ile yapılırsa sonuç ne olur?', '0 (ondalık kısım atılır).'),
        ('Değişken adında boşluk yerine ne kullanılabilir?', 'Alt çizgi (_).'),
        ('Java büyük-küçük harf duyarlı mıdır?', 'Evet.'),
        ('camelCase nedir?', 'İlk kelime küçük, sonraki kelimelerin ilk harfi büyük yazılan gösterim.'),
        ('SCREAMING_SNAKE_CASE genellikle ne için kullanılır?', 'Sabitler için.'),
    ],
}
