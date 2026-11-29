from ders_uret import U, C, K, KONUM, SONUC

DERS = {
    'no': 15, 'kisa': 'Atama ve Karşılaştırma Operatörleri',
    'baslik': 'Atama ve Karşılaştırma Operatörleri',
    'ozet': '=, +=, -=, *=, /=, %= atama operatörleri ve ==, !=, >, <, >=, <= karşılaştırma operatörleri.',
    'video': None,
    'kazanim': ['Atama operatörlerini kısa ve uzun hâliyle yazar.', 'Bir değişkenin değerinin adım adım nasıl değiştiğini izler.',
                'Karşılaştırma operatörlerinin true/false sonucunu tahmin eder.', '= ile == farkını açıklar.'],
    'hazirlik': ['Java sınıfını aç.', '“x = 15” tablosunu (3. adım) tahtaya boş olarak çiz; öğrenciler sonuçları doldursun.'],
    'giris': ('Kumbaranızda 15 lira var. 3 lira attınız, 2 lira harcadınız, sonra paranız ikiye katlandı. Kaç liranız oldu?',
              '15 + 3 = 18, 18 − 2 = 16, 16 × 2 = 32 lira. Bilgisayar da her adımda değişkenin değerini günceller; bugün bunu kısa yazmanın yolunu (+=, -=, *=) göreceğiz.'),
    'bolumler': [
        ('Bölüm 1 · Atama operatörleri', [
            {'baslik': 'Basit atama (=)', 'dk': 5, 'bloklar': [
                ('anlat', ['Değişkenlere değer atamak için atama operatörleri kullanılır: eşittir, artı eşittir, eksi eşittir, çarpı eşittir, bölü eşittir ve mod eşittir. En çok kullanılan eşittir operatörüdür.',
                           'Eşittir basit atama operatörüdür: sağdaki değeri soldaki değişkene atar. Değişken en son atanan değeri taşır.']),
                ('goster', [
                    f'main içindekileri sil. {C("int sayi1 = 10;")} ve {C("System.out.println(sayi1);")} yaz → çalıştır.' + SONUC('10'),
                ]),
            ]},
            {'baslik': 'Kısaltılmış atama operatörleri', 'dk': 10, 'bloklar': [
                ('goster', [
                    f'{C("sayi1 += 5;")} ekle, yazdır → çalıştır.' + SONUC('15'),
                    f'Satırı {C("sayi1 -= 5;")} yap → çalıştır.' + SONUC('5'),
                    f'{C("sayi1 *= 5;")} → ' + SONUC('50'),
                    f'{C("sayi1 /= 5;")} → ' + SONUC('2'),
                    f'{C("sayi1 %= 5;")} → ' + SONUC('0'),
                ]),
                ('table', ['Kısa hâli', 'Uzun hâli', 'sayi1 = 10 iken sonuç'], [
                    [C('sayi1 += 5'), C('sayi1 = sayi1 + 5'), '15'],
                    [C('sayi1 -= 5'), C('sayi1 = sayi1 - 5'), '5'],
                    [C('sayi1 *= 5'), C('sayi1 = sayi1 * 5'), '50'],
                    [C('sayi1 /= 5'), C('sayi1 = sayi1 / 5'), '2'],
                    [C('sayi1 %= 5'), C('sayi1 = sayi1 % 5'), '0'],
                ]),
                ('anlat', ['Bunları birer kısaltma olarak düşünebiliriz. sayi1 += 5, sayi1 = sayi1 + 5\'in kısaltılmış hâlidir: değişkenin değeri neyse 5 ekleyip tekrar kendisine atar. İster uzun ister kısa hâlini tercih edebilirsiniz.']),
            ]},
            {'baslik': 'Hepsi bir arada: x = 15', 'dk': 10, 'bloklar': [
                ('sor', 'Çalıştırmadan önce tahmin edin: x = 15 ile başlayıp sırayla +=3, -=2, *=2, /=4, %=2 uygularsak her adımda x kaç olur?',
                 '18, 16, 32, 8, 0. Tahminleri tahtadaki tabloya yazdır, sonra çalıştırıp karşılaştır.', 'Sınıfa sor (çalıştırmadan önce)'),
                ('code', 'Atama operatörleri', r'''int x = 15;
System.out.println("x = " + x);

x += 3;
System.out.println("x += 3 " + x);
x -= 2;
System.out.println("x -= 2 " + x);
x *= 2;
System.out.println("x *= 2 " + x);
x /= 4;
System.out.println("x /= 4 " + x);
x %= 2;
System.out.println("x %= 2 " + x);'''),
                ('code', 'Çıktı', 'x = 15\nx += 3 18\nx -= 2 16\nx *= 2 32\nx /= 4 8\nx %= 2 0', 'text'),
            ]},
        ]),
        ('Bölüm 2 · Karşılaştırma operatörleri', [
            {'baslik': 'Karşılaştırma ve boolean sonuç', 'dk': 15, 'bloklar': [
                ('anlat', ['Karşılaştırma operatörleri iki değeri birbiriyle karşılaştırmak için kullanılır. Sonuç olarak boolean yani mantıksal bir değer verir: karşılaştırma sağlanıyorsa true, sağlanmıyorsa false.']),
                ('goster', [
                    f'Satırları sil; {C("int x = 15;")} ve {C("int y = 8;")} yaz.',
                    f'{C("System.out.println(\"x ile y eşit mi: \" + (x == y));")} → çalıştır.' + SONUC('false'),
                    f'y\'yi 15 yapıp tekrar çalıştır.' + SONUC('true. Sonra y\'yi 8\'e geri al.'),
                    'Koddaki diğer satırları sırayla ekle ve çalıştır.',
                ]),
                ('code', 'Karşılaştırma', r'''int x = 15;
int y = 8;

System.out.println("x ile y eşit mi: " + (x == y));              // false
System.out.println("x ile y farklı mı: " + (x != y));            // true
System.out.println("x y'den büyük mü: " + (x > y));              // true
System.out.println("x y'den küçük mü: " + (x < y));              // false
System.out.println("x y'den büyük veya eşit mi: " + (x >= y));   // true
System.out.println("x y'den küçük veya eşit mi: " + (x <= y));   // false'''),
                ('table', ['Operatör', 'Anlamı'], [
                    [C('=='), 'Eşit mi?'], [C('!='), 'Farklı mı? (eşit değil mi?)'], [C('>'), 'Büyük mü?'],
                    [C('<'), 'Küçük mü?'], [C('>='), 'Büyük veya eşit mi?'], [C('<='), 'Küçük veya eşit mi?'],
                ]),
                ('anlat', ['Unutmamamız gereken: tek eşittir atama yapar, çift eşittir karşılaştırma yapar. Ünlem işareti bir koşulun değilini, yani tersini alır; != farklı mı sorusudur.',
                           'Bu karşılaştırmaları özellikle if komutunda çok sık kullanacağız.']),
                ('sor', 'x = 8 ile x == 8 arasındaki fark nedir?', 'x = 8 x\'e 8 değerini atar. x == 8 ise “x 8\'e eşit mi?” diye sorar ve true/false sonucu verir.'),
                ('guncel', 'Bir uygulama “Şifreler eşleşmiyor” uyarısını, iki şifre kutusunu karşılaştırarak verir. 18 yaş sınırı olan bir uygulama ' + C('yas >= 18') + ' karşılaştırmasını kullanır.'),
            ]},
            {'baslik': 'Kapanış ve çıkış bileti', 'dk': 4, 'bloklar': [
                ('anlat', ['Atama ve karşılaştırma operatörleri konumuz bu şekilde.']),
                ('cikis', ['x = 10 iken x *= 3 sonrası x kaç olur?', '“Farklı mı?” sorusu hangi operatörle sorulur?', 'Karşılaştırma operatörlerinin sonucu hangi tiptedir?'],
                 '1. 30 · 2. != · 3. boolean (true/false)'),
            ]},
        ]),
    ],
    'tekrar': [
        ('x += 5 ifadesinin uzun hâli nedir?', 'x = x + 5'),
        ('x = 20 iken x %= 6 sonrası x kaçtır?', '2'),
        ('= ile == farkı nedir?', '= atama yapar; == eşitliği karşılaştırır.'),
        ('!= ne anlama gelir?', 'Eşit değil mi / farklı mı?'),
        ('x = 15, y = 8 iken x <= y sonucu nedir?', 'false'),
        ('Karşılaştırma sonuçları en çok hangi komutta kullanılır?', 'if komutunda.'),
    ],
}
