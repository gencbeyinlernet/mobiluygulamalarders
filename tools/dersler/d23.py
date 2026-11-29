from ders_uret import U, C, K, KONUM, SONUC
from ortak2 import yeni_proje, HELLO_SIL, INFER, onclick, text_ayarla, ALT_ENTER, ID_NOT, YENI_SURUM_NOT

DERS = {
    'no': 23, 'kisa': 'if-else if: Not Hesaplama',
    'baslik': 'Karar Yapıları 5: if-else if ile Not Hesaplama',
    'ozet': 'Birden çok koşul için if-else if yapısı; üç notun ortalamasını alıp 5\'lik sistemdeki karşılığını gösteren uygulama.',
    'video': ('iyJfPmO1bhM', 23),
    'kazanim': ['if, if-else ve if-else if farkını açıklar.', 'Üç EditText\'ten not alıp ortalama hesaplar.',
                'Aralık kontrolünü && ile yazar.', 'Hiçbir koşula uymayan durum için son else kullanır.'],
    'hazirlik': ['Not aralıkları tablosunu tahtaya yaz.', 'Test için not üçlüleri hazırla (100,100,100 · 0,0,0 · 110,100,100 · 50,60,70).'],
    'giris': ('Karnede 100 üzerinden 78 alan bir öğrencinin 5\'lik sistemde notu kaçtır? Bunu bulmak için kaç farklı aralığa bakarız?',
              '78, 70–84 aralığında olduğu için 4\'tür. 0\'dan 5\'e altı farklı aralık var; yani altı koşulu sırayla kontrol etmek gerekir. Bunu if-else if ile yapacağız.'),
    'bolumler': [
        ('Bölüm 1 · if-else if', [
            {'baslik': 'Üç karar yapısının farkı', 'dk': 6, 'bloklar': [
                ('code', 'if-else if yapısı', r'''if (koşul1) {
    // koşul1 true ise
} else if (koşul2) {
    // koşul1 false, koşul2 true ise
} else if (koşul3) {
    // önceki koşullar false, koşul3 true ise
} else {
    // hiçbiri sağlanmazsa
}'''),
                ('table', ['Yapı', 'Ne zaman?'], [
                    [C('if'), 'Koşul true ise bir şey yap; değilse hiçbir şey yapma'],
                    [C('if-else'), 'İki durum: doğruysa şunu, değilse bunu yap'],
                    [C('if-else if'), 'Birden fazla koşul: sırayla kontrol et, ilk doğru olanı çalıştır'],
                ]),
                ('anlat', ['if-else if\'te ilk koşul kontrol edilir; true ise komutları çalışır. false ise else if ile ikinci koşula bakılır. Bu şekilde birden fazla koşulu sırayla kontrol edebiliyoruz.']),
            ]},
        ]),
        ('Bölüm 2 · Not uygulaması', [
            {'baslik': 'Ekran tasarımı', 'dk': 10, 'bloklar': [
                ('goster', [
                    yeni_proje('NotHesapla'),
                    HELLO_SIL,
                    f'Palette → {U("Text")} → {U("Plain Text")}\'i üç kez sürükle (biraz sola yakın, sağda düğmeye yer kalsın). Üçünün de {C("Name")} yazısını sil.',
                    f'{U("hint")}\'leri yap: {C("1. notu giriniz")}, {C("2. notu giriniz")}, {C("3. notu giriniz")}. (İlkini yazıp {K("Ctrl","C")}, diğerlerine {K("Ctrl","V")} ile yapıştırıp numarayı değiştir.)',
                    f'Sağa bir {U("Button")}. ' + text_ayarla('ONAYLA').replace('Düğmeyi seç; ', ''),
                    onclick('onayla'),
                    INFER,
                ]),
            ]},
            {'baslik': 'Kodlama', 'dk': 18, 'bloklar': [
                ('goster', [
                    f'{U("MainActivity.java")}: {C("EditText nesne1, nesne2, nesne3;")} ve {C("onCreate")}\'te üç {C("findViewById")}.',
                    f'{C("onayla")} metodunu yaz. Üç {C("parseInt")} satırını bir kez yazıp kopyala-yapıştır ile çoğalt, numaraları değiştir.',
                    'İlk if\'i ve Toast\'ı yazınca kopyalayıp else if\'lere yapıştır; yalnızca aralığı ve mesajı değiştir.',
                    ALT_ENTER,
                    'Çalıştır ve test et: 100, 100, 100.' + SONUC('“5 ile geçtiniz”'),
                    '110, 100, 100.' + SONUC('“Girilen not bilgileri hatalıdır”'),
                    '0, 0, 0.' + SONUC('“0 ile kaldınız”'),
                ]),
                ('code', 'MainActivity.java → onayla', r'''public void onayla(View view) {
    int sayi1 = Integer.parseInt(nesne1.getText().toString());
    int sayi2 = Integer.parseInt(nesne2.getText().toString());
    int sayi3 = Integer.parseInt(nesne3.getText().toString());

    float ort = (sayi1 + sayi2 + sayi3) / 3;

    if (ort >= 0 && ort < 25) {
        Toast.makeText(this, "0 ile kaldınız", Toast.LENGTH_LONG).show();
    } else if (ort >= 25 && ort < 50) {
        Toast.makeText(this, "1 ile kaldınız", Toast.LENGTH_LONG).show();
    } else if (ort >= 50 && ort < 60) {
        Toast.makeText(this, "2 ile geçtiniz", Toast.LENGTH_LONG).show();
    } else if (ort >= 60 && ort < 70) {
        Toast.makeText(this, "3 ile geçtiniz", Toast.LENGTH_LONG).show();
    } else if (ort >= 70 && ort < 85) {
        Toast.makeText(this, "4 ile geçtiniz", Toast.LENGTH_LONG).show();
    } else if (ort >= 85 && ort <= 100) {
        Toast.makeText(this, "5 ile geçtiniz", Toast.LENGTH_LONG).show();
    } else {
        Toast.makeText(this, "Girilen not bilgileri hatalıdır", Toast.LENGTH_LONG).show();
    }
}'''),
                ('table', ['Ortalama', 'Sonuç'], [
                    ['0 – 24', '0 ile kaldınız'], ['25 – 49', '1 ile kaldınız'], ['50 – 59', '2 ile geçtiniz'],
                    ['60 – 69', '3 ile geçtiniz'], ['70 – 84', '4 ile geçtiniz'], ['85 – 100', '5 ile geçtiniz'],
                    ['Diğer', 'Girilen not bilgileri hatalıdır'],
                ]),
                ('anlat', ['Ortalama bölme işlemi olduğu için ondalıklı çıkabilir; bu yüzden float tanımladık.',
                           'Son else\'ten sonra koşul yazmıyoruz: önceki koşulların hiçbirine uymayan her durum buraya düşer.']),
                ('ek', C('(sayi1 + sayi2 + sayi3) / 3') + ' tam sayı bölmesidir; ondalık kısım atılır (ör. 299/3 = 99). Bu programda aralık sınırları tam sayı olduğu için sonuç değişmez. Kesin ortalama için ' + C('/ 3f') + ' yazılır: 99.666...'),
                ('not', 'Videoda Infer Constraints unutulup görünümler üst üste biniyor; sonra yapılıyor. Sınıfta bunu bilerek gösterebilirsin. ' + ID_NOT),
                ('sor', '110, 0, 0 notlarını girersek ne olur? Program bu hatayı yakalar mı?',
                 'Ortalama 36 çıkar, “1 ile kaldınız” der. Program her notu ayrı kontrol etmediği için 110\'u yakalayamaz. Çözüm: önce her notun 0–100 arasında olduğunu kontrol eden bir if eklemek.'),
            ]},
            {'baslik': 'Kapanış ve çıkış bileti', 'dk': 4, 'bloklar': [
                ('anlat', ['Birden fazla koşulu kullanabildiğimiz if-else if yapısı bu şekilde.']),
                ('cikis', ['if-else if\'te son else ne zaman çalışır?', 'Ortalama 84,5 ise hangi mesaj çıkar?', '“ort 50 ile 60 arasında” koşulu nasıl yazılır?'],
                 '1. Hiçbir koşul sağlanmadığında · 2. “4 ile geçtiniz” · 3. ort >= 50 && ort < 60'),
            ]},
        ]),
    ],
    'tekrar': [
        ('if-else if ne zaman kullanılır?', 'Birden fazla koşulun sırayla kontrol edilmesi gerektiğinde.'),
        ('Ortalama için neden float kullandık?', 'Bölme sonucu ondalıklı çıkabilir.'),
        ('Aralık kontrolünde iki koşulu birleştiren operatör hangisidir?', '&& (ve).'),
        ('Koşullardan biri true olunca sonraki else if\'ler kontrol edilir mi?', 'Hayır; ilk doğru koşulun bloğu çalışır, gerisi atlanır.'),
    ],
}
