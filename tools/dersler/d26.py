from ders_uret import U, C, K, KONUM, SONUC
from ortak2 import yeni_proje, HELLO_SIL, INFER, onclick, text_ayarla, ALT_ENTER, ID_NOT, YENI_SURUM_NOT

DERS = {
    'no': 26, 'kisa': 'while ve do-while',
    'baslik': 'Döngüler 2: while, do-while ve Faktöriyel',
    'ozet': 'Belirli ve belirsiz döngü; while ve do-while farkı; girilen sayının faktöriyelini hesaplayan uygulama.',
    'video': ('eYJx1fj49Ao', 26),
    'kazanim': ['Belirli ve belirsiz döngü farkını açıklar.', 'while ile faktöriyel hesaplar.',
                'while ile do-while farkını açıklar.', 'long tipini büyük sonuçlar için kullanır.'],
    'hazirlik': ['Faktöriyeli hatırlat: 5! = 1·2·3·4·5 = 120.', 'Uygulamayı önceden dene.'],
    'giris': ('Bir oyunda “canın 0 olana kadar oynamaya devam et” kuralı var. Oyun kaç tur sürer? Önceden bilebilir miyiz?',
              'Bilemeyiz; oyuncuya bağlıdır. Tekrar sayısı önceden bilinmeyen, bir şarta bağlı döngülere belirsiz döngü denir. while ve do-while bunun için kullanılır.'),
    'bolumler': [
        ('Bölüm 1 · while ve do-while', [
            {'baslik': 'Belirli ve belirsiz döngü', 'dk': 6, 'bloklar': [
                ('anlat', ['Önceki dersimizde for döngüsünün belirli döngü olduğunu söyledik: başlangıç değeri, bitiş şartı ve artış miktarı bellidir; for\'un kaç kez tekrar edeceğini biliriz.',
                           'while ve do-while ise belirsiz döngülerde de kullanılabilir: tekrar sayısını bilmeyiz; şart sürdüğü sürece döngü devam eder, şart sağlanmadığı anda biter.',
                           'Bugünkü örnekte while\'ı for gibi kullanacağız: sayaç tanımlayacak, sayaca göre şart koyacak ve döngü içinde sayacı artıracağız.']),
                ('code', 'while ve do-while yapısı', r'''while (koşul) {
    // koşul true olduğu sürece tekrar eder
}

do {
    // önce bir kez çalışır, sonra koşula bakılır
} while (koşul);'''),
                ('guncel', 'Müzik uygulamasında “tekrar modu açık olduğu sürece şarkıyı çal”; video yüklenirken “bağlantı kurulana kadar dene” — kaç tur süreceği baştan bilinmez.'),
            ]},
        ]),
        ('Bölüm 2 · Faktöriyel uygulaması', [
            {'baslik': 'Ekran tasarımı', 'dk': 6, 'bloklar': [
                ('goster', [
                    yeni_proje('Faktoriyel'),
                    HELLO_SIL,
                    f'{U("Plain Text")}: {C("Name")}\'i sil, {U("hint")}: {C("Bir sayı giriniz")}.',
                    f'{U("Button")}: text {C("HESAPLA")}, onClick {C("onayla")}.',
                    f'{U("TextView")}: text {C("Sonuç:")}.',
                    INFER,
                ]),
            ]},
            {'baslik': 'while ile faktöriyel', 'dk': 15, 'bloklar': [
                ('goster', [
                    f'{C("EditText nesne1;")}, {C("TextView nesne2;")} ve {C("onCreate")}\'te iki {C("findViewById")}.',
                    f'{C("onayla")} metodunu yaz. Önce bilerek {C("nesne2.setText(sonuc);")} yaz.' + SONUC('Kırmızı çizilir: setText long değeri doğrudan kabul etmez.'),
                    f'Satırı {C("nesne2.setText(\"Sonuç: \" + sonuc);")} yap.' + SONUC('Hata kaybolur.'),
                    'Çalıştır: 5 → HESAPLA.' + SONUC('Sonuç: 120'),
                    '6 → ' + SONUC('Sonuç: 720') + ' 10 → ' + SONUC('Sonuç: 3628800'),
                ]),
                ('code', 'MainActivity.java → onayla (while)', r'''public void onayla(View view) {
    int sayi = Integer.parseInt(nesne1.getText().toString());
    int sayac = 1;
    long sonuc = 1;

    while (sayac <= sayi) {
        sonuc = sonuc * sayac;
        sayac++;
    }

    nesne2.setText("Sonuç: " + sonuc);
}'''),
                ('anlat', ['Sayacı 0\'dan değil 1\'den başlatıyoruz; çünkü çarpma işleminde 0 yutan elemandır, sonuç 0 çıkar. Sonucu da 1\'den başlatıyoruz.',
                           'Faktöriyel çok hızlı büyüdüğü için sonucu long tanımlıyoruz. Döngü sayaç kullanıcının girdiği sayıya eşit olana kadar sürüyor; her turda sonucu sayaçla çarpıp sayacı mutlaka artırıyoruz.']),
                ('table', ['Tur', 'sayac', 'sonuc (5! için)'], [
                    ['1', '1', '1'], ['2', '2', '2'], ['3', '3', '6'], ['4', '4', '24'], ['5', '5', '120'],
                ]),
                ('sor', 'sayac++ satırını unutursak ne olur?', 'sayac hep 1 kalır, koşul hiç false olmaz: sonsuz döngü. Uygulama donar. (Sınıfta denemeyin ya da hemen ■ ile durdurun.)'),
                ('ek', 'long en fazla 20!\'i doğru tutabilir. 21! ve üstünde taşma olur ve yanlış (hatta negatif) sonuç çıkar; bu bir mantık hatasıdır (Ders 17).'),
            ]},
            {'baslik': 'do-while ile aynı uygulama', 'dk': 10, 'bloklar': [
                ('goster', [
                    f'{C("while (sayac <= sayi)")} satırını kes ({K("Ctrl","X")}), döngü bloğunun kapanış {C("}")}\'ının sonuna yapıştır ve sonuna noktalı virgül ekle.',
                    f'Bloğun başına {C("do")} yaz.',
                    'Çalıştır: 5, 6, 10.' + SONUC('Aynı sonuçlar: 120, 720, 3628800.'),
                ]),
                ('code', 'MainActivity.java → onayla (do-while)', r'''public void onayla(View view) {
    int sayi = Integer.parseInt(nesne1.getText().toString());
    int sayac = 1;
    long sonuc = 1;

    do {
        sonuc = sonuc * sayac;
        sayac++;
    } while (sayac <= sayi);

    nesne2.setText("Sonuç: " + sonuc);
}''', 'java', (5, 8)),
                ('anlat', ['do-while\'ın while\'dan tek farkı şu: while\'da şart sağlanmıyorsa döngü içindeki kodlar hiç çalışmaz. do-while\'da şart sağlanmasa bile kodlar en az bir kez çalışır.']),
                ('table', ['', 'while', 'do-while'], [
                    ['Şart ne zaman kontrol edilir?', 'Başta', 'Sonda'],
                    ['Şart baştan false ise', 'Hiç çalışmaz', 'Bir kez çalışır'],
                    ['Sonda noktalı virgül', 'Yok', C('while (koşul);')],
                ]),
                ('sor', 'Kullanıcı 0 girerse while ve do-while sürümleri ne sonuç verir?', 'İkisi de 1 verir (0! = 1, doğru). while\'da döngü hiç çalışmaz, sonuç 1 kalır; do-while\'da döngü bir kez çalışır: 1 × 1 = 1. Farkı görmek için sayac\'ı 5\'ten başlatıp sayi = 1 ile deneyebilirsin.'),
            ]},
            {'baslik': 'Kapanış ve çıkış bileti', 'dk': 4, 'bloklar': [
                ('anlat', ['while ve do-while komutlarına değindik ve faktöriyel hesapladık.']),
                ('cikis', ['Belirsiz döngü ne demektir?', 'Şart baştan false olsa bile en az bir kez çalışan döngü hangisidir?', 'Faktöriyel hesabında sonuç değişkeni neden 1\'den başlar?'],
                 '1. Tekrar sayısı önceden bilinmeyen, şarta bağlı döngü · 2. do-while · 3. 0 ile çarpım her zaman 0 verir'),
            ]},
        ]),
    ],
    'tekrar': [
        ('for ile while farkı nedir?', 'for belirli döngüdür; while belirsiz döngülerde de kullanılabilir.'),
        ('while ile do-while farkı nedir?', 'do-while şart sağlanmasa bile en az bir kez çalışır.'),
        ('5! kaçtır?', '120'),
        ('Sonsuz döngü neden oluşur?', 'Koşul hiç false olmazsa (ör. sayacı artırmayı unutmak).'),
        ('Faktöriyel sonucu için neden long kullanıldı?', 'Sonuç çok hızlı büyür; int yetmez.'),
    ],
}
