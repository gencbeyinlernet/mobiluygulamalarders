"""Java derslerinde ortak kullanılan bloklar."""
from ders_uret import U, C, K, KONUM, SONUC

SINIF_OLUSTUR = [
    f'{U("File → New → New Project")} → {U("Empty Activity")} (yeni sürümlerde {U("Empty Views Activity")}) → {U("Next")}; {U("Language: Java")}, {U("Minimum SDK: API 21")} → {U("Finish")}.' + SONUC('Proje oluşur; sol panelde dosyalar görünür.'),
    f'Sol panelde {U("app → java")} altındaki paket klasörüne (ör. {U("com.example.myapplication")}, ilk sıradaki) <strong>sağ tıkla</strong> → {U("New")} → {U("Java Class")}.' + KONUM('Ana haritada 5') + SONUC('Sınıf adı soran küçük pencere açılır; altta ' + U('Class') + ' seçili olmalı.'),
    f'Ad olarak Türkçe karakter kullanmadan bir isim yaz (ör. {C("JavaEgitim")}) → {K("Enter")}.' + SONUC(C('public class JavaEgitim { }') + ' içeren dosya açılır.'),
]

SUNUM = f'Kodları sınıfa büyük göstermek için: {U("View → Appearance → Enter Presentation Mode")}. Çıkmak için aynı menüden {U("Exit Presentation Mode")}.'

MAIN_YAZ = [
    f'Süslü parantezlerin içine tıkla, küçük harflerle {C("main")} yaz, {K("Tab")}.' + SONUC(C('public static void main(String[] args) { }') + ' metodu otomatik oluşur.'),
    f'main\'in içine {C("sout")} yaz, {K("Tab")}.' + SONUC(C('System.out.println();') + ' komutu oluşur.'),
]

CALISTIR = (f'Sol paneldeki sınıf dosyasına sağ tıkla → {U("Run \'JavaEgitim.main()\'")} ya da kod satırının solundaki yeşil {U("▶")} simgesine tıkla. '
            f'Videoda {U("Run ... with Coverage")} seçiliyor; o da olur.' + SONUC('Alttaki ' + U('Run') + ' panelinde çıktı görünür.'))

CALISTIR_NOT = ('Bu derslerde kodlar telefonda değil, bilgisayarda çalışan sade bir Java programı olarak denenir; çıktı altta '
                + U('Run') + ' panelinde görünür. Android Studio sürümünüzde main çalışmazsa aynı kodu bir çevrim içi Java derleyicisinde (ör. “online java compiler”) deneyebilirsiniz.')
