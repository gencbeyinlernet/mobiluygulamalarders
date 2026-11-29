from ders_uret import U, C, K, KONUM, SONUC
from ortak import CALISTIR

DERS = {
    'no': 14, 'kisa': 'Sabitler ve Aritmetik Operatörler',
    'baslik': 'Sabitler ve Aritmetik Operatörler',
    'ozet': 'final ile sabit tanımlama; +, -, *, /, % aritmetik operatörleri ve ++, -- ile artırma/azaltma.',
    'video': ('d1KHTS_AoAA', 14),
    'kazanim': ['final ile sabit tanımlar.', 'Değişken ile sabit farkını açıklar.',
                '+, -, *, /, % operatörlerini kullanır.', '++ ve -- ile değeri 1 artırır/azaltır.'],
    'hazirlik': ['Ders 13\'teki Java sınıfını aç.', 'Mod (%) işlemi için birkaç bölme örneği hazırla (15 ÷ 9 = 1, kalan 6).'],
    'giris': ('Pi sayısı (3,14...) hiç değişir mi? Peki bir oyundaki puanınız?',
              'Pi hiç değişmez: sabittir. Puan sürekli değişir: değişkendir. Java\'da değişmemesi gereken değerleri final ile sabit yaparız; böylece yanlışlıkla değiştirilemezler.'),
    'bolumler': [
        ('Bölüm 1 · Sabitler', [
            {'baslik': 'final ile sabit tanımlama', 'dk': 10, 'bloklar': [
                ('anlat', ['Değişkenler, program içinde verilerimizi sakladığımız ve istediğimiz yerde değerini değiştirebildiğimiz ortamlardı. Sabite ise yalnızca tanımlarken değer atanır ve bu değer program içinde değiştirilemez.',
                           'Sabit tanımlamak için final ifadesini kullanıyoruz. Sabitleri değişkenlerle karışmasın diye büyük harflerle yazmayı unutmayalım.']),
                ('goster', [
                    f'main içindeki eski satırları sil. {C("final int SAYI1 = 5;")} yaz.',
                    f'{C("final String ISIM = \"İbrahim\";")} yaz.',
                    f'Altına {C("SAYI1 = 6;")} yaz.' + SONUC('SAYI1 kırmızı çizilir: sabite sonradan değer atanamaz.'),
                    f'{C("ISIM = \"Bilgin\";")} yaz.' + SONUC('Bu da kırmızı çizilir.'),
                    'Hatalı iki satırı sil. ' + C('System.out.println(SAYI1 + " " + ISIM);') + ' yaz.',
                    CALISTIR.replace("JavaEgitim", "SinifAdi"),
                ]),
                ('code', 'Sabitler', r'''final int SAYI1 = 5;
final String ISIM = "İbrahim";

// SAYI1 = 6;        // HATA: sabite yeni değer atanamaz
// ISIM = "Bilgin";  // HATA

System.out.println(SAYI1 + " " + ISIM);   // 5 İbrahim'''),
                ('guncel', 'Bir sınav uygulamasında ' + C('final int MAX_NOT = 100;') + ', bir oyunda ' + C('final int CAN_SAYISI = 3;') + ' gibi değerler sabit yapılır.'),
                ('sor', 'KDV oranı gibi bir değeri neden sabit (final) yaparız?', 'Program içinde yanlışlıkla değiştirilmesin diye. Değişmesi gerektiğinde yalnızca tanımlandığı tek satır düzeltilir.'),
            ]},
        ]),
        ('Bölüm 2 · Aritmetik operatörler', [
            {'baslik': 'Toplama, çıkarma, çarpma, bölme', 'dk': 12, 'bloklar': [
                ('anlat', ['Operatör olarak aritmetik, karşılaştırma, mantıksal ve atama operatörleri var. Matematiksel işlem yaparken sıklıkla aritmetik operatörleri kullanacağız.']),
                ('goster', [
                    f'{C("int sayi1 = 10;")} ve {C("int sayi2 = 20;")} yaz.',
                    f'{C("System.out.println(sayi1 + sayi2);")} → çalıştır.' + SONUC('30'),
                    f'{C("System.out.println(sayi1 - sayi2);")} ekle → çalıştır.' + SONUC('-10'),
                    f'Önceki iki satırın başına {C("//")} koyarak yorum satırı yap ({K("Ctrl", "/")} kısayolu).',
                    f'{C("System.out.println(sayi1 * sayi2);")} → çalıştır.' + SONUC('200'),
                    f'{C("System.out.println(sayi2 / sayi1);")} → çalıştır.' + SONUC('2'),
                ]),
                ('code', 'Aritmetik', r'''int sayi1 = 10;
int sayi2 = 20;

System.out.println(sayi1 + sayi2);   // 30
System.out.println(sayi1 - sayi2);   // -10
System.out.println(sayi1 * sayi2);   // 200
System.out.println(sayi2 / sayi1);   // 2'''),
                ('anlat', ['Çarpma için x kullanmıyoruz; x bir harftir. Çarpma için yıldız (*) karakterini, bölme için de eğik çizgiyi (/) kullanıyoruz.']),
                ('ek', C('//') + ' ile başlayan satır yorum satırıdır; Java onu çalıştırmaz. Kodu silmeden geçici olarak devre dışı bırakmak ya da açıklama yazmak için kullanılır.'),
                ('sor', '7 / 2 işleminin sonucu Java\'da kaçtır?', '3. İki int bölününce ondalık kısım atılır. 3.5 için en az biri ondalıklı olmalı: 7.0 / 2.'),
            ]},
            {'baslik': 'Mod (%) operatörü', 'dk': 8, 'bloklar': [
                ('goster', [
                    f'Değerleri {C("sayi1 = 15;")} ve {C("sayi2 = 9;")} yap.',
                    f'{C("System.out.println(sayi1 % sayi2);")} → çalıştır.' + SONUC('6'),
                ]),
                ('anlat', ['Yüzde işareti en çok karıştırılan operatördür. Mod işlemi yapar, yani bölme işleminden kalanı verir. 15\'i 9\'a böldüğümüzde kalan 6\'dır.']),
                ('guncel', 'Mod ile bir sayının tek mi çift mi olduğu bulunur: ' + C('sayi % 2') + ' sonucu 0 ise çift, 1 ise tektir. Saatlerde 25. saat ' + C('25 % 24 = 1') + ' yani gece 1\'dir.'),
                ('sor', '17 % 5 kaçtır? 20 % 4?', '17 % 5 = 2 (17 = 5×3 + 2). 20 % 4 = 0 (tam bölünür).'),
            ]},
            {'baslik': '++ ve -- operatörleri', 'dk': 6, 'bloklar': [
                ('goster', [
                    f'{C("sayi1++;")} ve altına {C("System.out.println(sayi1);")} yaz → çalıştır.' + SONUC('15 iken 16 olur.'),
                    f'{C("sayi2--;")} ve {C("System.out.println(sayi2);")} → çalıştır.' + SONUC('9 iken 8 olur.'),
                ]),
                ('code', '++ ve --', r'''int sayi1 = 15;
int sayi2 = 9;
sayi1++;                      // 1 artırır
System.out.println(sayi1);   // 16
sayi2--;                      // 1 azaltır
System.out.println(sayi2);   // 8'''),
                ('anlat', ['++ ifadesi değişkenin değerini 1 artırır, -- ise 1 azaltır.']),
                ('guncel', 'Instagram\'da bir gönderiyi beğenince beğeni sayısı ' + C('begeni++') + ', beğeniyi geri alınca ' + C('begeni--') + ' gibi çalışır.'),
            ]},
            {'baslik': 'Kapanış ve çıkış bileti', 'dk': 4, 'bloklar': [
                ('anlat', ['Bu dersimizde sabitlere ve aritmetik operatörlere değindik: artı, eksi, çarpı, bölü, mod, ++ ve --. Sabitlerin final ifadesi ile tanımlandığını gördük.']),
                ('cikis', ['Sabit tanımlamak için hangi kelime kullanılır?', 'Bölme işleminden kalanı veren operatör hangisidir?', 'x = 5 iken x++ sonrası x kaç olur?'],
                 '1. final · 2. % · 3. 6'),
            ]},
        ]),
    ],
    'tekrar': [
        ('Değişken ile sabit farkı nedir?', 'Değişkenin değeri program içinde değiştirilebilir; sabitin değiştirilemez.'),
        ('Sabit isimleri nasıl yazılır?', 'Büyük harflerle.'),
        ('Çarpma ve bölme için hangi işaretler kullanılır?', '* ve /'),
        ('15 % 9 kaçtır?', '6'),
        ('++ ve -- ne yapar?', 'Değişkeni 1 artırır / 1 azaltır.'),
        ('Yorum satırı nasıl yazılır?', 'Satırın başına // konur.'),
    ],
}
