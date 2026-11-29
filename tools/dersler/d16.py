from ders_uret import U, C, K, KONUM, SONUC

DERS = {
    'no': 16, 'kisa': 'Mantıksal Operatörler',
    'baslik': 'Mantıksal Operatörler: ve (&&), veya (||), değil (!)',
    'ozet': 'İki veya daha fazla karşılaştırmayı birlikte değerlendiren &&, || ve ! operatörleri ve doğruluk tabloları.',
    'video': ('B3BvSUuEu0w', 16),
    'kazanim': ['&& (ve) operatörünün sonucunu bulur.', '|| (veya) operatörünün sonucunu bulur.',
                '! (değil) ile bir sonucun tersini alır.', 'Doğruluk tablosunu kullanır.'],
    'hazirlik': ['Ders 15\'teki x = 15, y = 8 kodunu aç.', 'Doğruluk tablosunu tahtaya çiz.'],
    'giris': ('Okul kantinine girmek için “öğrenci kartı VE maske” gerekiyor; kütüphaneye girmek için “öğrenci kartı VEYA öğretmen kartı” yeterli. Hangisi daha zor?',
              'VE daha zordur: iki şart birlikte sağlanmalı. VEYA\'da birinin sağlanması yeter. Java\'da bunlar && ve || operatörleridir.'),
    'bolumler': [
        ('Bölüm 1 · ve (&&)', [
            {'baslik': 'Mantıksal operatörler', 'dk': 4, 'bloklar': [
                ('anlat', ['Mantıksal operatörler iki veya daha fazla karşılaştırma işlemini aynı anda değerlendirmek için kullanılır. Sonuç yine true ya da false şeklinde boolean bir değerdir.',
                           'Temel olarak üç mantıksal operatörümüz var: ve (and), veya (or) ve değil (not).']),
                ('table', ['Operatör', 'Adı', 'Ne zaman true?'], [
                    [C('&&'), 've (and)', 'İki karşılaştırma da true ise'],
                    [C('||'), 'veya (or)', 'En az biri true ise'],
                    [C('!'), 'değil (not)', 'Sonucu tersine çevirir'],
                ]),
            ]},
            {'baslik': '&& örnekleri', 'dk': 10, 'bloklar': [
                ('goster', [
                    f'{C("int x = 15;")} ve {C("int y = 8;")} olduğunu kontrol et.',
                    f'Koddaki üç && satırını yaz. {C("&")} işaretine ampersand denir: {K("Shift", "6")}.',
                    'Her satırı yazmadan önce sınıfa sonucu sor, sonra çalıştır.' + SONUC('true, false, false'),
                ]),
                ('code', 've (&&)', r'''int x = 15;
int y = 8;

System.out.println(x == 15 && y == 8);   // true  && true  = true
System.out.println(x == 10 && y == 8);   // false && true  = false
System.out.println(x == 15 && y == 7);   // true  && false = false'''),
                ('anlat', ['Ve işleminde iki şartın da aynı anda true olması gerekir. Karşılaştırmalardan biri ya da ikisi false ise sonuç false olur.']),
                ('guncel', 'Giriş ekranı: “kullanıcı adı doğru <strong>&&</strong> şifre doğru” ise giriş yapılır. İkisinden biri yanlışsa giriş olmaz. (Ders 21\'de bunu kodlayacağız.)'),
            ]},
        ]),
        ('Bölüm 2 · veya (||) ve değil (!)', [
            {'baslik': '|| örnekleri', 'dk': 10, 'bloklar': [
                ('goster', [
                    f'{C("|")} işaretine dik çizgi (pipe) denir: Türkçe klavyede {K("AltGr", "-")} (ya da {K("AltGr", "<")}).',
                    'Koddaki dört || satırını yaz, her birini önce tahmin ettirip sonra çalıştır.' + SONUC('true, true, true, false'),
                ]),
                ('code', 'veya (||)', r'''System.out.println(x == 15 || y == 8);   // true  || true  = true
System.out.println(x == 10 || y == 8);   // false || true  = true
System.out.println(x == 15 || y == 7);   // true  || false = true
System.out.println(x == 10 || y == 7);   // false || false = false'''),
                ('anlat', ['Veya işleminde karşılaştırmalardan en az biri true ise sonuç true olur. Sonucun false olması için iki karşılaştırmanın da false olması gerekir.']),
                ('sor', 'Bir sinema uygulaması “öğrenci || 65 yaş üstü” olana indirim veriyor. 70 yaşında, öğrenci olmayan biri indirim alır mı?', 'Evet. || için bir şartın true olması yeter.'),
            ]},
            {'baslik': 'Değil (!) ve doğruluk tablosu', 'dk': 8, 'bloklar': [
                ('code', 'değil (!)', r'''System.out.println(!true);    // false
System.out.println(!false);   // true'''),
                ('anlat', ['Değilini alma operatörü ünlem işaretidir. true\'nun değili false, false\'un değili true\'dur.']),
                ('table', ['A', 'B', 'A && B', 'A || B', '!A'], [
                    ['true', 'true', 'true', 'true', 'false'],
                    ['true', 'false', 'false', 'true', 'false'],
                    ['false', 'true', 'false', 'true', 'true'],
                    ['false', 'false', 'false', 'false', 'true'],
                ]),
                ('sor', 'x = 15, y = 8 iken !(x > y) sonucu nedir?', 'x > y true\'dur; değili false olur.'),
            ]},
            {'baslik': 'Kapanış ve çıkış bileti', 'dk': 4, 'bloklar': [
                ('anlat', ['En az iki karşılaştırmayı aynı anda değerlendirmek için ve, veya, değil gibi mantıksal operatörleri kullanıyoruz. if komutlarında bunları sıklıkla kullanacağız.']),
                ('cikis', ['true && false sonucu nedir?', 'true || false sonucu nedir?', '!true sonucu nedir?'], '1. false · 2. true · 3. false'),
            ]},
        ]),
    ],
    'tekrar': [
        ('Mantıksal operatörler ne işe yarar?', 'İki veya daha fazla karşılaştırmayı birlikte değerlendirir.'),
        ('&& ne zaman true verir?', 'İki karşılaştırma da true ise.'),
        ('|| ne zaman false verir?', 'İki karşılaştırma da false ise.'),
        ('! operatörü ne yapar?', 'Sonucun tersini (değilini) alır.'),
        ('x = 15, y = 8 iken (x == 15 && y == 7) sonucu nedir?', 'false'),
    ],
}
