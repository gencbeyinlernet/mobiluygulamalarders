"""Uygulama (Activity) derslerinde ortak bloklar."""
from ders_uret import U, C, K, KONUM, SONUC


def yeni_proje(ad):
    return (f'{U("File → New → New Project")} → {U("Empty Views Activity")} (videodaki eski sürümde {U("Empty Activity")}) → {U("Next")}. '
            f'{U("Name")}: {C(ad)}, {U("Language")}: {U("Java")} → {U("Finish")}.' + SONUC('Klasörlerin oluşmasını bekle; yeşil ▶ aktif olunca hazırdır.'))


HELLO_SIL = f'{U("activity_main.xml")} → {U("Design")}. Ortadaki Hello World! yazısını seçip {K("Delete")} ile sil.'

INFER = f'Boş alana tıkla → {U("Infer Constraints")} (tasarım haritasında 4).' + SONUC('Kırmızı ünlemler kaybolur. Bunu unutursan görünümler uygulamada sol üstte üst üste biner.')


def onclick(metot):
    return (f'Düğmeyi seç; Attributes\'ın üstündeki arama (büyüteç) kutusuna {C("onClick")} yaz, çıkan kutuya {C(metot)} yaz, {K("Enter")}.'
            + SONUC('Düğmeye basılınca ' + C(metot) + ' metodu çalışacak.'))


def text_ayarla(metin):
    return f'Düğmeyi seç; Attributes arama kutusuna {C("text")} yaz, değeri {C(metin)} yap.'


ALT_ENTER = f'Kırmızı görünen sınıf adlarının (EditText, Button, View, Toast...) üzerine gelip {K("Alt", "Enter")} → {U("Import class")}.' + SONUC('En üste import satırları eklenir, kırmızılık gider.')

ID_NOT = ('Kodlardaki ' + C('R.id.editTextText') + ' gibi id\'ler sürüme göre farklı olabilir (ör. ' + C('editTextTextPersonName') + '). '
          'Kendi id\'ni öğrenmek için ' + U('activity_main.xml') + ' → ' + U('Code') + '\'da ' + C('android:id="@+id/..."') + ' satırına bak ya da ' + C('R.id.') + ' yazınca çıkan listeden seç.')

YENI_SURUM_NOT = ('Yeni şablonda ' + C('onCreate') + ' içinde ' + C('EdgeToEdge') + ' ve ' + C('ViewCompat') + ' satırları da bulunur; onları silme, kendi satırlarını ' + C('setContentView') + '\'dan sonra ekle. '
                  + C('package') + ' satırı da sende farklıdır.')

TOAST_ACIKLAMA = ('table', ['Parça', 'Anlamı'], [
    [C('Toast.makeText(...)'), 'Ekranın altında kısa süreli mesaj oluşturur.'],
    [C('this') + ' / ' + C('MainActivity.this'), 'Mesajın gösterileceği aktivite (bulunduğumuz ekran).'],
    [C('"..."'), 'Gösterilecek mesaj.'],
    [C('Toast.LENGTH_LONG') + ' / ' + C('LENGTH_SHORT'), 'Mesajın ekranda kalma süresi: uzun / kısa.'],
    [C('.show()'), 'Mesajı gösterir. Unutulursa mesaj çıkmaz!'],
])

BOS_GIRIS_SOR = ('sor', 'Kutuyu boş bırakıp düğmeye basarsak ne olur?',
                 'Uygulama kapanır (çöker). Boş metin sayıya çevrilemez; Logcat\'te kırmızı ' + C('NumberFormatException') + ' hatası görünür. İstersen sınıfta deneyip Logcat\'te hatayı göster. Bunu önlemeyi ileride göreceğiz.')
