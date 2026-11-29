"""Ana sayfadaki ders listesini dersler/ klasöründeki sayfalardan üretir.

Kullanım: python3 tools/index_uret.py
"""
import html
import os
import re

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

GRUPLAR = [
    ('Android Studio, arayüz ve görünümler', 1, 11),
    ('Java temelleri ve hata ayıklama', 12, 18),
    ('Karar yapıları', 19, 24),
    ('Döngüler', 25, 99),
]


def ders_bilgi(no):
    p = os.path.join(KOK, 'dersler', f'ders-{no:02d}.html')
    if not os.path.exists(p):
        return None
    s = open(p, encoding='utf-8').read()
    h1 = re.search(r'<h1>(.*?)</h1>', s, re.S).group(1).strip()
    lead = re.search(r'<p class="lead">(.*?)</p>', s, re.S).group(1).strip()
    lead = re.sub(r'\s*Toplam süre:.*$', '', lead)
    return h1, lead


def kart(no, baslik, ozet):
    return (f'      <li>\n        <a class="lesson-card" href="dersler/ders-{no:02d}.html">\n'
            f'          <span class="step-num">{no}</span>\n          <div>\n'
            f'            <h3>{baslik}</h3>\n            <p>{ozet}</p>\n          </div>\n        </a>\n      </li>\n')


def main():
    dersler = {}
    no = 1
    while True:
        b = ders_bilgi(no)
        if not b:
            break
        dersler[no] = b
        no += 1
    son = no - 1
    out = ''
    for ad, a, z in GRUPLAR:
        items = [n for n in range(a, min(z, son) + 1)]
        if not items:
            continue
        out += f'    <h2>{ad} <small style="color:var(--muted);font-weight:500">· Ders {items[0]}–{items[-1]}</small></h2>\n    <ol class="lesson-list">\n'
        for n in items:
            out += kart(n, *dersler[n])
        out += '    </ol>\n\n'
    out += ('    <ol class="lesson-list" style="margin-top:12px">\n      <li>\n        <div class="lesson-card soon">\n'
            f'          <span class="step-num">{son + 1}</span>\n          <div>\n            <h3>Sonraki ders</h3>\n'
            '            <p>Yakında eklenecek.</p>\n          </div>\n        </div>\n      </li>\n    </ol>\n')
    p = os.path.join(KOK, 'index.html')
    s = open(p, encoding='utf-8').read()
    s = re.sub(r'    <h2>(Dersler|Android Studio, arayüz).*?(?=  </main>)', out, s, count=1, flags=re.S)
    open(p, 'w', encoding='utf-8').write(s)
    print('index güncellendi:', son, 'ders')


if __name__ == '__main__':
    main()
