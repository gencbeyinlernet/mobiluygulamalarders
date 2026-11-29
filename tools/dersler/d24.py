from ders_uret import U, C, K, KONUM, SONUC
from ortak2 import yeni_proje, HELLO_SIL, INFER, onclick, text_ayarla, ALT_ENTER, ID_NOT, YENI_SURUM_NOT

DERS = {
    'no': 24, 'kisa': 'switch-case',
    'baslik': 'Karar Yapıları 6: switch-case ile Ay Uygulaması',
    'ozet': 'switch-case yapısı (case, break, default); rakam olarak girilen ayı yazıya çeviren uygulama.',
    'video': ('jPjdjZxd3u0', 24),
    'kazanim': ['switch-case yapısını yazar.', 'break\'in görevini açıklar.', 'default ile beklenmeyen değerleri yakalar.',
                'switch-case ile if-else if arasında seçim yapar.'],
    'hazirlik': ['12 ayı tahtaya numaralarıyla yaz.', 'Uygulamayı önceden dene.'],
    'giris': ('Asansörde 3\'e basınca 3. kata, 5\'e basınca 5. kata gider. Asansör “3 mü? değil. 4 mü? değil. 5 mi?” diye tek tek mi soruyor?',
              'Asansör doğrudan basılan düğmeye karşılık gelen kata gider. Tek bir değerin birçok sabit seçenekten hangisi olduğuna bakmak için switch-case kullanılır; uzun if-else zincirlerinden daha okunaklıdır.'),
    'bolumler': [
        ('Bölüm 1 · switch-case', [
            {'baslik': 'Yapı ve kurallar', 'dk': 8, 'bloklar': [
                ('code', 'switch-case yapısı', r'''switch (ifade) {
    case 1:
        // ifade 1 ise
        break;
    case 2:
        // ifade 2 ise
        break;
    default:
        // hiçbir case'e uymuyorsa
}'''),
                ('anlat', ['Karar yapılarında en çok kullanılan komutlardan biri switch-case\'tir. if\'e göre görünümü daha sade ve kolay okunduğu için çok durumlu işlemlerde büyük kolaylık sağlar.',
                           'switch\'ten sonra parantez içine int, String ya da char bir ifade yazılır. Her case bir durumdur ve iki nokta üst üste ile biter; her case\'in sonuna break ekleriz.',
                           'Hiçbir case\'e uymayan durum için default kullanılır; if\'teki else gibi düşünülebilir. default kullanmak zorunlu değildir.']),
                ('table', ['switch ifadesinin tipi', 'case yazımı'], [
                    [C('int'), C('case 1:')], [C('String'), C('case "Ocak":') + ' (çift tırnak)'], [C('char'), C("case 'A':") + ' (tek tırnak)'],
                ]),
                ('sor', 'break yazmayı unutursak ne olur?', 'Program alttaki case\'lere de “düşer” ve onları da çalıştırır (ör. 1 girilince ay önce Ocak, sonra Şubat... olur ve en sonuncusu kalır). Sınıfta bir break\'i silip deneyerek gösterebilirsin.'),
            ]},
        ]),
        ('Bölüm 2 · Ay uygulaması', [
            {'baslik': 'Ekran tasarımı', 'dk': 6, 'bloklar': [
                ('goster', [
                    yeni_proje('AyUygulama'),
                    HELLO_SIL,
                    f'{U("Plain Text")} ekle; {C("Name")}\'i sil; {U("hint")}: {C("Ayı rakam olarak giriniz")}.',
                    f'Bir {U("Button")}. ' + text_ayarla('ONAYLA').replace('Düğmeyi seç; ', ''),
                    onclick('onayla'),
                    INFER,
                ]),
            ]},
            {'baslik': 'Kodlama', 'dk': 18, 'bloklar': [
                ('goster', [
                    f'{C("EditText nesne1;")} ve {C("onCreate")}\'te {C("findViewById")}.',
                    f'{C("onayla")} metodunu yaz. İlk case\'i yazınca ({C("case 1: ... break;")}) kopyalayıp 12 kez yapıştır, numaraları ve ay adlarını değiştir.',
                    'Çalıştır: 1 → ONAYLA.' + SONUC('Kutuda “Ocak” yazar.'),
                    'Kutuyu temizleyip 12 → ' + SONUC('“Aralık”'),
                    '13 ya da -5 → ' + SONUC('default olmadan hiçbir şey değişmez; default ekleyince “Hatalı giriş yaptınız”.'),
                ]),
                ('code', 'MainActivity.java → onayla', r'''public void onayla(View view) {
    int sayi1 = Integer.parseInt(nesne1.getText().toString());
    String ay = "";

    switch (sayi1) {
        case 1: ay = "Ocak"; break;
        case 2: ay = "Şubat"; break;
        case 3: ay = "Mart"; break;
        case 4: ay = "Nisan"; break;
        case 5: ay = "Mayıs"; break;
        case 6: ay = "Haziran"; break;
        case 7: ay = "Temmuz"; break;
        case 8: ay = "Ağustos"; break;
        case 9: ay = "Eylül"; break;
        case 10: ay = "Ekim"; break;
        case 11: ay = "Kasım"; break;
        case 12: ay = "Aralık"; break;
        default: ay = "Hatalı giriş yaptınız";
    }

    nesne1.setText(ay);
}''', 'java', (18,)),
                ('anlat', ['Kullanıcının girdiği değeri tam sayıya çevirip sayi1\'e alıyoruz. ay adında boş bir String tanımlıyoruz. switch ile sayi1\'i değerlendiriyor, her case\'te ay değişkenine ayın adını atayıp break ile switch\'ten çıkıyoruz.',
                           'Sonunda ay\'ı setText ile tekrar EditText\'e yazdırıyoruz.']),
                ('not', 'Videoda bir satırda noktalı virgül unutulup hata alınıyor; sınıfta da sık yapılan bir hatadır. ' + ID_NOT),
                ('guncel', 'Telefonun takvim uygulaması, tarih bilgisini (ör. 2026-03-...) ekranda “Mart” olarak göstermek için ayın numarasını adına çevirir.'),
                ('sor', 'Bu uygulamayı if-else if ile yazsaydık kaç tane else if gerekirdi? Hangisi daha okunaklı?', '1 if + 11 else if + 1 else. switch-case daha sade ve okunaklıdır.'),
            ]},
            {'baslik': 'Kapanış ve çıkış bileti', 'dk': 4, 'bloklar': [
                ('anlat', ['switch-case konusu bu şekilde.']),
                ('cikis', ['Her case\'in sonuna ne yazılır?', 'Hiçbir case\'e uymayan durum için ne kullanılır?', 'switch içinde String kullanırsak case nasıl yazılır?'],
                 '1. break; · 2. default · 3. case "metin":'),
            ]},
        ]),
    ],
    'tekrar': [
        ('switch-case hangi durumlarda tercih edilir?', 'Tek bir değerin birçok sabit seçenekle karşılaştırıldığı çok durumlu işlemlerde.'),
        ('break ne işe yarar?', 'switch\'ten çıkılmasını sağlar; unutulursa alttaki case\'ler de çalışır.'),
        ('default zorunlu mudur?', 'Hayır, isteğe bağlıdır.'),
        ('switch ifadesi hangi tiplerde olabilir?', 'int, String, char (ve benzeri).'),
    ],
    'ekler': [('Bonus görev', [
        ('guncel', '<p>Aynı uygulamayı haftanın günleri için yazın: 1 → Pazartesi … 7 → Pazar. Hafta sonunu ayrıca belirtmek için ' + C('case 6: case 7: gun = "Hafta sonu"; break;') + ' gibi iki case\'i birleştirmeyi deneyin.</p>', 'Hızlı bitirenler için'),
    ])],
}
