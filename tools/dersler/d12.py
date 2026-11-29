from ders_uret import U, C, K, KONUM, SONUC
from ortak import SINIF_OLUSTUR, SUNUM, MAIN_YAZ, CALISTIR, CALISTIR_NOT

DERS = {
    'no': 12, 'kisa': 'Java ve Değişkenler',
    'baslik': 'Java Programlama: Ekrana Yazdırma ve Değişkenler',
    'ozet': 'Java sınıfı ve main metodu, ekrana yazdırma (System.out.println), değişken tanımlama ve isimlendirme, tam sayı veri tipleri (byte, short, int, long, char).',
    'video': ('PM8xv6zF-uE', 12), 'sure': 'yaklaşık 2 ders saati',
    'kazanim': ['Java sınıfı oluşturup main metodunu yazar.', 'System.out.println ile ekrana yazdırır.',
                'Değişken tanımlar ve değer atar.', 'Tam sayı veri tiplerini ve aralıklarını söyler.'],
    'hazirlik': ['Android Studio\'da yeni bir proje aç ve bir Java sınıfının çalıştığını önceden dene.', 'Veri tipleri tablosunu tahtaya yaz ya da yansıt.'],
    'giris': ('Bir oyunda puanınız, can sayınız, oyuncu adınız sürekli değişiyor. Bilgisayar bu bilgileri nerede saklıyor olabilir?',
              'Hafızadaki adlandırılmış kutularda: değişkenlerde. puan, can, oyuncuAdi gibi isimler verilir; değerleri oyun boyunca değişir. Bugün ilk değişkenlerimizi tanımlayacağız.'),
    'bolumler': [
        ('Bölüm 1 · İlk Java programı', [
            {'baslik': 'Giriş', 'dk': 3, 'bloklar': [
                ('anlat', ['Şu ana kadar yerleşimleri, görünümleri, aktiviteyi ve yaşam döngüsünü gördük. Bu dersimizden itibaren Java programlamayı, komut yapısını ve değişkenleri incelemeye başlayacağız.',
                           'Hatırlarsanız bir mobil uygulamada iki dosya vardı: MainActivity.java, Java kodlarımızın bulunduğu yer; activity_main.xml, ekran görünümüyle ilgili düzenlemelerin yapıldığı yer.']),
            ]},
            {'baslik': 'Java sınıfı oluşturma', 'dk': 6, 'bloklar': [
                ('goster', SINIF_OLUSTUR),
                ('anlat', ['public class JavaEgitim diye, her yerden ulaşılabilir, yani public erişim belirleyicisine sahip bir sınıf tanımlamış olduk.']),
                ('ek', SUNUM, 'İpucu'),
            ]},
            {'baslik': 'main metodu ve ekrana yazdırma', 'dk': 8, 'bloklar': [
                ('goster', MAIN_YAZ + [
                    f'Parantez içine {C("\"Merhaba Java severler\"")} yaz.',
                    CALISTIR,
                    f'Alt satıra yine {C("sout")} + {K("Tab")}, içine {C("\"Mobil uygulamalar dersi\"")} yaz ve tekrar çalıştır.' + SONUC('İki yazı alt alta görünür.'),
                ]),
                ('code', 'JavaEgitim.java', r'''public class JavaEgitim {
    public static void main(String[] args) {
        System.out.println("Merhaba Java severler");
        System.out.println("Mobil uygulamalar dersi");
    }
}'''),
                ('code', 'Çıktı', 'Merhaba Java severler\nMobil uygulamalar dersi', 'text'),
                ('anlat', ['main metodu programın başlayıp bittiği yerdir. Programlama öğrenirken ilk öğrenilen komut ekrana yazı yazdırmaktır. sout yazıp Tab\'a basınca System.out.println komutu oluşuyor.']),
                ('not', CALISTIR_NOT),
                ('sor', 'println\'daki “ln” ne işe yarıyor olabilir? Bir de “print” var.', 'ln (line) yazdıktan sonra alt satıra geçer. System.out.print ise alt satıra geçmez; sonraki yazı aynı satıra eklenir. İki satırı print ile yazıp farkı göster.'),
            ]},
        ]),
        ('Bölüm 2 · Değişkenler', [
            {'baslik': 'Değişken nedir, neden farklı tipler var?', 'dk': 5, 'bloklar': [
                ('anlat', ['Programlama dilinde ekrana yazdırmadan sonra öğrenilecek ikinci şey değişkenlerdir: değişken tanımlamak ve değişkenlere değer atamak.',
                           'Kullanıcının gireceği bilgileri ve hesaplamaların sonuçlarını önceden bilemeyiz; bu yüzden bu verilerin yerine isim kullanırız. Bunlara değişken diyoruz.',
                           'Neden farklı değişken tipleri var? Tamamen hafıza kullanımıyla ilgili. byte, short, int, long hepsi tam sayı ama hafızada kapladıkları alan farklı. Hafızayı verimli kullanmak için farklı tipler var.']),
                ('guncel', 'Bir oyunda: oyuncu adı (metin → String), seviye (küçük tam sayı → byte/int), toplam puan (büyük tam sayı → int/long). Her bilgi uygun kutuya konur.'),
            ]},
            {'baslik': 'String değişken tanımlama', 'dk': 8, 'bloklar': [
                ('goster', [
                    'main\'in içindeki satırları sil.',
                    f'Şunu yaz: {C("String isim = \"İbrahim Bilgin\";")} (S büyük harf).',
                    f'Altına {C("sout")} + {K("Tab")} → içine tırnaksız {C("isim")} yaz.',
                    f'Altına bir {C("sout")} daha → içine tırnaklı {C("\"isim\"")} yaz.',
                    'Çalıştır.' + SONUC('İlk satırda “İbrahim Bilgin”, ikinci satırda “isim” yazar.'),
                ]),
                ('code', 'Değişken tanımlama', r'''String isim = "İbrahim Bilgin";
System.out.println(isim);     // değişkenin değeri: İbrahim Bilgin
System.out.println("isim");   // tırnak içi metin: isim'''),
                ('anlat', ['Önce değişkenin tipi (String), yanında değişkenin adı (isim), eşittirden sonra değeri (İbrahim Bilgin) yazılır. Java\'da her komuttan sonra noktalı virgül koymayı unutmuyoruz; komutun bittiği anlamına gelir.',
                           'Tırnaksız isim değişkenin değerini, tırnaklı "isim" ise yazının kendisini yazdırır.']),
                ('sor', 'System.out.println("isim") ile System.out.println(isim) neden farklı sonuç verir?', 'Tırnak içindeki her şey düz metindir. Tırnaksız yazılan isim ise değişkenin adıdır; Java onun içindeki değeri yazdırır.'),
            ]},
            {'baslik': 'Atama ve isimlendirme kuralları', 'dk': 6, 'bloklar': [
                ('code', 'Önce tanımla, sonra ata', r'''String isim;
isim = "İbrahim Bilgin";'''),
                ('anlat', ['Değişkeni tanımladıktan sonra istediğimiz yerde değer atayabiliriz. Eşittir işareti atama yapar: sağdaki değer soldaki değişkene atanır. Bir değişken en son hangi değer atandıysa onu taşır.',
                           'Karşılaştırma için kullanılan çift eşittiri (==) ilerleyen derslerde göreceğiz.']),
                ('table', ['Kural', 'Yanlış', 'Doğru'], [
                    ['Sayı ile başlamaz', C('1sayi'), C('sayi1')],
                    ['Boşluk içermez', C('soy isim'), C('soyIsim')],
                    ['Alt çizgi ($ hariç) dışında özel karakter içermez', C('not-1'), C('not_1')],
                    ['Türkçe karakter kullanılmaz', C('öğrenci'), C('ogrenci')],
                    ['Java\'nın özel kelimeleri kullanılmaz', C('int'), C('sayi')],
                ]),
                ('sor', 'Şu isimlerden hangileri geçersiz: yas, 2ders, ogrenci_no, class, ad soyad?', 'Geçersiz: 2ders (sayıyla başlıyor), class (Java\'nın özel kelimesi), ad soyad (boşluk var).'),
            ]},
            {'baslik': 'Tam sayı veri tipleri', 'dk': 12, 'bloklar': [
                ('anlat', ['Değişkenleri iki gruba ayırabiliriz: ilkel (primitive) tipler ve referans tipleri. Sınıf, arayüz ve String referans tiplerdir.',
                           'İlkel tiplerden tam sayı tipleri byte, short, int, long ve char\'dır. Farkları hafızada kapladıkları alandır.']),
                ('table', ['Tip', 'Hafıza', 'Aralık'], [
                    [C('byte'), '1 bayt', '-128 … 127'],
                    [C('short'), '2 bayt', '-32.768 … 32.767'],
                    [C('int'), '4 bayt', '-2.147.483.648 … 2.147.483.647'],
                    [C('long'), '8 bayt', '-9.223.372.036.854.775.808 … 9.223.372.036.854.775.807'],
                    [C('char'), '2 bayt', '0 … 65.535 (tek karakter)'],
                ]),
                ('not', 'Videoda byte için “-127 ile 127” deniyor; doğrusu <strong>-128 ile 127</strong>\'dir.'),
                ('goster', [
                    f'{C("byte sayi1 = 127;")} yaz. Sonra değeri {C("128")} yap.' + SONUC('128 kırmızı çizilir: aralık aşıldı. Geri 127 yap.'),
                    f'{C("short sayi2 = 32767;")}, {C("int sayi3 = 2147483647;")}, {C("long sayi4 = 9223372036854775807L;")} yaz.' + SONUC('long değerin sonundaki L harfi zorunludur.'),
                    f'{C("char sayi5 = \'A\';")} yaz (tek tırnak).',
                    f'{C("System.out.println(sayi5);")} → çalıştır.' + SONUC('A yazar.'),
                    f'Satırı {C("System.out.println(sayi5 + 1);")} yap → çalıştır.' + SONUC('66 yazar.'),
                ]),
                ('code', 'Tam sayı tipleri', r'''byte sayi1 = 127;
short sayi2 = 32767;
int sayi3 = 2147483647;
long sayi4 = 9223372036854775807L;
char sayi5 = 'A';

System.out.println(sayi5);       // A
System.out.println(sayi5 + 1);   // 66'''),
                ('anlat', ['char tek bir karakter alır ve tek tırnakla yazılır. Her karakterin bir ASCII kodu vardır ve bu kod bir tam sayıdır. Büyük A\'nın kodu 65\'tir; 1 eklediğimizde 66 sonucunu görürüz.']),
                ('sor', '\'A\' + 1 neden B değil de 66 yazdı?', 'Toplama işlemi karakterin sayı karşılığıyla (65) yapılır, sonuç sayı olarak yazılır. B görmek için sonucu tekrar char\'a çevirmek gerekir: (char)(sayi5 + 1).'),
                ('guncel', 'Instagram\'daki beğeni sayısı int ile tutulabilir. Ama dünya nüfusu (8 milyardan fazla) int\'e sığmaz (en fazla ~2,1 milyar); long gerekir.'),
            ]},
            {'baslik': 'Kapanış ve çıkış bileti', 'dk': 4, 'bloklar': [
                ('anlat', ['Java kodlamaya başladık; ekrana yazdırmayı ve tam sayı değişkenlerini gördük. Bir sonraki dersimizde görüşmek üzere.']),
                ('cikis', ['Ekrana yazı yazdıran komut nedir?', 'Java\'da her komut hangi işaretle biter?', 'Tek bir karakter tutan veri tipi hangisidir?'],
                 '1. System.out.println() · 2. Noktalı virgül (;) · 3. char'),
            ]},
        ]),
    ],
    'tekrar': [
        ('main metodu ne işe yarar?', 'Programın başlayıp bittiği yerdir.'),
        ('sout kısayolu neyi oluşturur?', 'System.out.println();'),
        ('Değişken tanımlarken sıra nedir?', 'Tip, ad, = değer, ;'),
        ('Eşittir (=) işareti ne yapar?', 'Sağdaki değeri soldaki değişkene atar.'),
        ('Değişken isimlendirme kuralları nelerdir?', 'Sayıyla başlamaz, boşluk ve özel karakter içermez ($ ve _ hariç), Türkçe karakter ve Java kelimeleri kullanılmaz.'),
        ('Tam sayı veri tipleri nelerdir?', 'byte, short, int, long, char.'),
        ('byte\'ın aralığı nedir?', '-128 ile 127.'),
        ('long değerin sonuna neden L yazılır?', 'Sayının long olduğunu belirtmek için; büyük sayılarda zorunludur.'),
    ],
}
