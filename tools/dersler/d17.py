from ders_uret import U, C, K, KONUM, SONUC
from ortak2 import ALT_ENTER

DERS = {
    'no': 17, 'kisa': 'Hata Türleri ve Logcat',
    'baslik': 'Hata Ayıklama 1: Hata Türleri ve Log Seviyeleri',
    'ozet': 'Yazım hatası (syntax error), çalışma zamanı hatası (runtime error), mantık hatası (logic error) ve Log.v, Log.d, Log.i, Log.w, Log.e ile Logcat\'te mesaj izleme.',
    'video': None,
    'kazanim': ['Üç hata türünü örnekle açıklar.', 'Yazım hatasını Android Studio önerileriyle düzeltir.',
                'İşlem önceliğinden kaynaklanan mantık hatasını bulur.', 'Beş log seviyesini kullanır ve Logcat\'te filtreler.'],
    'hazirlik': ['Herhangi bir projede MainActivity.java\'yı aç.', 'Logcat panelinin yerini bul (ana haritada 9).',
                 '“Bir şeyin çalışıp yanlış sonuç verdiği” bir günlük hayat örneği düşün (ör. yanlış ayarlanmış alarm).'],
    'giris': ('Bir tarifte “1 kaşık tuz” yerine “1 kase tuz” yazılmış olsa, yemek yapılır mı? Yapılırsa nasıl olur?',
              'Yemek yapılır ama tadı berbat olur: her şey “çalışır” ama sonuç yanlıştır. Programlamada bunun adı mantık hatasıdır ve bulması en zor hatadır. Bugün üç hata türünü göreceğiz.'),
    'bolumler': [
        ('Bölüm 1 · Üç hata türü', [
            {'baslik': 'Yazım hatası (syntax error)', 'dk': 6, 'bloklar': [
                ('anlat', ['Mobil uygulama geliştirirken çeşitli hatalardan dolayı uygulama istenen şekilde çalışmayabilir. Bu hataları genelde üçe ayırırız.',
                           'Birincisi yazım hatası: kodların ya da değişkenlerin yanlış yazılmasından kaynaklanır. İngilizcesi syntax error.']),
                ('goster', [
                    f'{U("MainActivity.java")}\'yı aç. {C("onCreate")} içinde {C("setContentView")} kelimesindeki bir t harfini sil.' + SONUC('Kelime kırmızı çizilir.'),
                    f'Kırmızı kelimenin üzerine gel ya da {K("Alt", "Enter")}\'a bas.' + SONUC('Hata açıklaması ve düzeltme önerileri görünür.'),
                    'Öneriyi seç ya da harfi geri yaz.' + SONUC('Kırmızılık kaybolur.'),
                ]),
                ('anlat', ['En kolay bulunan hata yazım hatasıdır; çünkü editör bunu program çalışmadan bizi otomatik uyarır.']),
            ]},
            {'baslik': 'Çalışma zamanı hatası (runtime error)', 'dk': 8, 'bloklar': [
                ('goster', [
                    f'{C("setContentView(...)")} satırının altına {C("System.out.println(10 / 0);")} yaz.' + SONUC('Yazım hatası yok; kod kırmızı değil (en fazla sarı uyarı).'),
                    'Yeşil ▶ ile çalıştır.' + SONUC('Uygulama açılır açılmaz kapanır ya da “uygulama durduruldu” uyarısı çıkar.'),
                    f'{U("Logcat")}\'i aç (ana haritada 9).' + SONUC('Kırmızı satırlarda ' + C('java.lang.ArithmeticException: divide by zero') + ' yazar.'),
                    'Satırı sil.',
                ]),
                ('anlat', ['Çalışma zamanı hatası program çalışmaya başladıktan sonra ortaya çıkar. Burada yazım hatası yok ama sıfıra bölme yapılamadığı için program çalışırken hata veriyor. İngilizcesi runtime error.']),
                ('sor', 'Bir hesap makinesi uygulamasında kullanıcı sıfıra bölmeye çalışırsa uygulama kapanmalı mı?', 'Hayır. İyi bir uygulama bunu önceden kontrol edip “Sıfıra bölünemez” gibi bir mesaj gösterir. Bunu if komutuyla yapmayı öğreneceğiz.'),
            ]},
            {'baslik': 'Mantık hatası (logic error)', 'dk': 8, 'bloklar': [
                ('sor', 'Notları 50, 50, 50 olan öğrencinin ortalaması kaçtır? Şimdi bilgisayara hesaplatalım.', '50. Bilgisayarın 116 bulması sınıfı şaşırtır; tam bu an mantık hatasını anlatmak için iyidir.', 'Sınıfa sor (önce)'),
                ('goster', [
                    f'{C("System.out.println(50 + 50 + 50 / 3);")} yaz → çalıştır.',
                    f'Logcat\'te {C("System.out")} satırına bak.' + SONUC('116 yazar.'),
                    f'Satırı {C("System.out.println((50 + 50 + 50) / 3);")} yap → çalıştır.' + SONUC('50 yazar.'),
                ]),
                ('code', 'Mantık hatası ve düzeltmesi', r'''System.out.println(50 + 50 + 50 / 3);     // 116  (YANLIŞ: önce 50/3=16 bölünür)
System.out.println((50 + 50 + 50) / 3);   // 50   (DOĞRU)'''),
                ('anlat', ['Mantık hatası bulunması en zor hatadır. Program hata vermeden çalışır ama sonuç yanlıştır. İşlem önceliğinde önce bölme yapıldığı için 50/3 = 16 bulunuyor, 50 + 50 + 16 = 116 oluyor. Parantez ekleyince doğru sonucu buluyoruz.',
                           'Mantık hatalarını kodları tek tek tarayarak çözebiliriz.']),
                ('table', ['Hata türü', 'İngilizcesi', 'Ne zaman fark edilir?', 'Örnek'], [
                    ['Yazım hatası', 'Syntax error', 'Kod yazılırken (kırmızı çizgi)', C('setConentView')],
                    ['Çalışma zamanı hatası', 'Runtime error', 'Program çalışırken (uygulama kapanır)', C('10 / 0')],
                    ['Mantık hatası', 'Logic error', 'Sonuç kontrol edilince', C('50 + 50 + 50 / 3')],
                ]),
                ('guncel', 'GPS uygulamasının sizi yanlış sokağa yönlendirmesi, bir oyunda puanın yanlış toplanması mantık hatasıdır: uygulama çalışır ama sonuç yanlıştır.'),
            ]},
        ]),
        ('Bölüm 2 · Log seviyeleri ve Logcat', [
            {'baslik': 'Beş log seviyesi', 'dk': 12, 'bloklar': [
                ('anlat', ['Çalışma zamanı hatalarını gidermek için debug, yani hata ayıklama yapabiliriz. Burada böcek simgesi hata ayıklama simgesidir.',
                           'Logcat\'e bilgi yazdırmak için Log komutunu kullanıyoruz: ayrıntı (verbose), hata ayıklama (debug), bilgi (info), uyarı (warn) ve hata (error).']),
                ('goster', [
                    f'{C("onCreate")} içine aşağıdaki kodu yaz.',
                    ALT_ENTER,
                    'Yeşil ▶ ile çalıştır.',
                ]),
                ('code', 'MainActivity.java → onCreate içine', r'''System.out.println(5 + 10);
Log.v("Ayrıntı", "İki sayı toplandı.");

System.out.println(5 * 10);
Log.d("Hata ayıklama", "İki sayının çarpımı");

System.out.println(10 / 5);
Log.i("Bilgi", "Bölme işlemi");

System.out.println(10 - 5);
Log.w("Uyarı", "Çıkarma işlemi");

System.out.println(10 % 5);
Log.e("Hata", "Mod işlemi");'''),
                ('table', ['Komut', 'Seviye', 'Logcat\'teki harf'], [
                    [C('Log.v'), 'Ayrıntı (verbose)', 'V'],
                    [C('Log.d'), 'Hata ayıklama (debug)', 'D'],
                    [C('Log.i'), 'Bilgi (info)', 'I'],
                    [C('Log.w'), 'Uyarı (warn)', 'W'],
                    [C('Log.e'), 'Hata (error)', 'E'],
                ]),
            ]},
            {'baslik': 'Logcat\'te filtreleme', 'dk': 8, 'bloklar': [
                ('goster', [
                    f'{U("Logcat")}\'i aç. Üstteki açılır kutudan çalışan emülatörü ve uygulamanı seçili olduğunu kontrol et.',
                    'Mesajlarımızın farklı renklerde göründüğünü göster (hata satırı kırmızı).',
                    f'Filtre kutusuna {C("level:error")} yaz.' + SONUC('Yalnızca “Hata: Mod işlemi” satırı kalır.'),
                    f'{C("level:warn")} yaz.' + SONUC('Uyarı ve daha önemli satırlar kalır.'),
                    f'{C("tag:Bilgi")} yaz.' + SONUC('Yalnızca “Bilgi: Bölme işlemi” kalır.'),
                ]),
                ('anlat', ['Logcat\'te istediğimiz kategorideki mesajları, hataları, uyarıları listeleyebiliyoruz. Mesajlarımızı ve yapılan işlemleri buradan takip edebiliyoruz.']),
                ('not', 'Eski sürümlerde (videodaki gibi) Logcat\'in üstünde seviye seçmek için ' + U('Verbose / Debug / Info / Warn / Error') + ' açılır kutusu vardır.'),
                ('sor', 'Bir uygulama satışa çıktığında yazılımcı Log.e mesajlarını neden önemser?', 'Log.e gerçek hataları gösterir; kullanıcı bir sorun yaşadığında hatanın nerede olduğunu bulmayı kolaylaştırır.'),
            ]},
            {'baslik': 'Kapanış ve çıkış bileti', 'dk': 4, 'bloklar': [
                ('anlat', ['Mobil uygulama geliştirirken karşımıza çıkacak hata türlerini ve hataların nasıl takip edileceğini gördük.']),
                ('cikis', ['Editörün kırmızı çizgiyle gösterdiği hata hangi türdür?', 'Program çalışır ama yanlış sonuç verirse buna ne denir?', 'Hata seviyesinde log yazdıran komut hangisidir?'],
                 '1. Yazım hatası (syntax error) · 2. Mantık hatası (logic error) · 3. Log.e'),
            ]},
        ]),
    ],
    'tekrar': [
        ('Üç hata türü nedir?', 'Yazım hatası, çalışma zamanı hatası, mantık hatası.'),
        ('Bulunması en kolay ve en zor hata hangileridir?', 'En kolay yazım hatası, en zor mantık hatası.'),
        ('10 / 0 neden çalışma zamanı hatasıdır?', 'Yazım olarak doğrudur ama program çalışırken sıfıra bölme yapılamadığı için hata verir.'),
        ('50 + 50 + 50 / 3 neden 116 çıkar?', 'Bölme toplamadan önce yapılır: 50/3 = 16, 50 + 50 + 16 = 116.'),
        ('Log seviyeleri nelerdir?', 'Verbose (v), Debug (d), Info (i), Warn (w), Error (e).'),
    ],
}
