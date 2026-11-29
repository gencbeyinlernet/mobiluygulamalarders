"""Ders sayfası üreteci (eğitmen rehberi formatı).

Kullanım: python3 tools/ders_uret.py tools/dersler/d09.py [diğerleri...]
Her veri dosyası DERS adında bir sözlük tanımlar.
"""
import html
import importlib.util
import os
import re
import sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLAYLIST = 'PLVU6ypii4YM8m7Mo6tgH7B7Au_5BVOjkW'


def esc(s):
    return html.escape(s, quote=False)


# ---- satır içi yardımcılar (veri dosyalarında kullanılır) ----
def U(t):
    """Arayüz öğesi."""
    return f'<span class="ui">{t}</span>'


def C(t):
    """Satır içi kod (kaçışlı)."""
    return f'<code class="inline">{esc(t)}</code>'


def K(*keys):
    return '+'.join(f'<kbd>{k}</kbd>' for k in keys)


def KONUM(t):
    return f'<span class="konum">{t}</span>'


def SONUC(t):
    return f'<span class="sonuc">{t}</span>'


# ---- kod renklendirme ----
def xml_renk(code):
    out = []
    for line in esc(code).split('\n'):
        line = re.sub(r'([\w:]+)="(.*?)"', '\x01\\1\x02"\\2"\x03', line)
        line = re.sub(r'(&lt;\?xml|\?&gt;|&lt;/?[\w.:-]+|/?&gt;)', r'<span class="t">\1</span>', line)
        line = line.replace('\x01', '<span class="a">').replace('\x02', '</span>=<span class="v">').replace('\x03', '</span>')
        out.append(line)
    return '\n'.join(out)


def kod_blok(baslik, kod, dil='java', vurgu=()):
    kod = kod.strip('\n')
    if dil == 'xml':
        body = xml_renk(kod)
    else:
        body = esc(kod)
    if vurgu:
        lines = body.split('\n')
        for i in vurgu:
            lines[i] = re.sub(r'^(\s*)(.*)$', r'\1<span class="hl">\2</span>', lines[i])
        body = '\n'.join(lines)
    t = f'      <p class="code-title">{baslik}</p>\n' if baslik else ''
    return t + f'<pre><code>{body}</code></pre>\n'


# ---- bloklar ----
def blok(b):
    tur = b[0]
    if tur == 'anlat':
        ps = ''.join(f'        <p class="say">“{s}”</p>\n' for s in b[1])
        return f'      <div class="block anlat">\n        <span class="tag anlat">Anlat</span>\n{ps}      </div>\n'
    if tur == 'goster':
        baslik = b[2] if len(b) > 2 else 'Göster'
        lis = ''.join(f'          <li>{li}</li>\n' for li in b[1])
        return f'      <div class="block goster">\n        <span class="tag goster">{baslik}</span>\n        <ol>\n{lis}        </ol>\n      </div>\n'
    if tur == 'sor':
        baslik = b[3] if len(b) > 3 else 'Sınıfa sor'
        return (f'      <div class="block sor">\n        <span class="tag sor">{baslik}</span>\n'
                f'        <p class="soru">“{b[1]}”</p>\n'
                f'        <details><summary>Beklenen cevap</summary><p>{b[2]}</p></details>\n      </div>\n')
    if tur in ('guncel', 'not', 'ek'):
        varsayilan = {'guncel': 'Güncel örnek', 'not': 'Not', 'ek': 'Ek bilgi'}[tur]
        baslik = b[2] if len(b) > 2 else varsayilan
        icerik = b[1] if b[1].lstrip().startswith('<') else f'<p>{b[1]}</p>'
        return f'      <div class="block {tur}">\n        <span class="tag {tur}">{baslik}</span>\n        {icerik}\n      </div>\n'
    if tur == 'code':
        return kod_blok(*b[1:])
    if tur == 'table':
        head = ''.join(f'<th>{h}</th>' for h in b[1])
        rows = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>\n' for r in b[2])
        return f'      <div class="table-wrap">\n        <table>\n          <thead><tr>{head}</tr></thead>\n          <tbody>\n{rows}          </tbody>\n        </table>\n      </div>\n'
    if tur == 'tree':
        return f'<pre class="tree">{esc(b[1])}</pre>\n'
    if tur == 'html':
        return b[1] + '\n'
    if tur == 'cikis':
        lis = ''.join(f'          <li>{q}</li>\n' for q in b[1])
        return (f'      <div class="block sor">\n        <span class="tag sor">Çıkış bileti</span>\n        <ol>\n{lis}        </ol>\n'
                f'        <details><summary>Cevaplar</summary><p>{b[2]}</p></details>\n      </div>\n')
    raise ValueError(tur)


def adim(no, a):
    sid = f'adim-{no}'
    body = ''.join(blok(b) for b in a['bloklar'])
    return (f'    <section class="step" id="{sid}">\n'
            f'      <div class="step-head"><span class="step-num">{no}</span><h3>{a["baslik"]}</h3><span class="sure">{a["dk"]} dk</span></div>\n'
            f'{body}    </section>\n\n')


LEGEND = '''    <div class="card">
      <h3>Bu rehber nasıl kullanılır?</h3>
      <ul class="legend">
        <li><span class="tag anlat">Anlat</span> sınıfa söyleyeceğin cümleler</li>
        <li><span class="tag goster">Göster</span> nereye tıklayacağın, sırayla</li>
        <li><span class="tag sor">Sınıfa sor</span> soru + beklenen cevap</li>
        <li><span class="tag guncel">Güncel örnek</span> günlük hayattan bağlantı</li>
        <li><span class="tag not">Not</span> dikkat</li>
        <li><span class="tag ek">Ek bilgi</span> videoda yok</li>
      </ul>
      <p style="margin:10px 0 0">Düğme yerleri için <a href="ders-01.html#adim-12">ana pencere haritası</a> (“ana haritada 3”) ve <a href="ders-01.html#adim-14">tasarım ekranı haritası</a> (“tasarım haritasında 7”) kullanılır.</p>
    </div>
'''


def sayfa(D, toplam):
    no = D['no']
    nn = f'{no:02d}'
    if D.get('video'):
        vid, idx = D['video']
        video = (f'    <div class="video">\n      <iframe src="https://www.youtube-nocookie.com/embed/{vid}" title="Ders {no} videosu" loading="lazy" '
                 f'allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>\n    </div>\n'
                 f'    <p class="source">Kaynak video: <a href="https://www.youtube.com/watch?v={vid}&amp;list={PLAYLIST}&amp;index={idx}" target="_blank" rel="noopener">YouTube\'da aç</a> · Anlatım: İbrahim Bilgin</p>\n')
    else:
        video = (f'    <p class="source">Kaynak video: <a href="https://www.youtube.com/playlist?list={PLAYLIST}" target="_blank" rel="noopener">oynatma listesindeki {no}. video</a> · Anlatım: İbrahim Bilgin</p>\n')
    kaz = ''.join(f'          <li>{k}</li>\n' for k in D['kazanim'])
    haz = ''.join(f'          <li>{k}</li>\n' for k in D['hazirlik'])
    toc = '        <li><a href="#giris">Dikkat çekme</a></li>\n'
    n = 0
    govde = ''
    for bolum, adimlar in D['bolumler']:
        govde += f'    <h2>{bolum}</h2>\n\n'
        for a in adimlar:
            n += 1
            toc += f'        <li><a href="#adim-{n}">{a["baslik"]}</a></li>\n'
            govde += adim(n, a)
    giris_soru, giris_cevap = D['giris']
    giris = (f'    <h2 id="giris">Dikkat çekme</h2>\n    <section class="step">\n'
             f'      <div class="step-head"><span class="step-num">0</span><h3>Derse giriş</h3><span class="sure">3 dk</span></div>\n'
             f'{blok(("sor", giris_soru, giris_cevap))}    </section>\n\n')
    ekler = ''
    for ek_baslik, ek_bloklar in D.get('ekler', []):
        ekler += f'    <h2>{ek_baslik}</h2>\n    <section class="step">\n' + ''.join(blok(b) for b in ek_bloklar) + '    </section>\n\n'
    tekrar = ''.join(f'    <details><summary>{i}. {q}</summary><p>{a}</p></details>\n' for i, (q, a) in enumerate(D['tekrar'], 1))
    prev = f'<a class="btn" href="ders-{no-1:02d}.html">← Ders {no-1}</a>' if no > 1 else '<a class="btn" href="../index.html">← Tüm dersler</a>'
    if no < toplam:
        nxt = f'<a class="btn" href="ders-{no+1:02d}.html">Ders {no+1} →</a>'
    else:
        nxt = f'<span class="btn" aria-disabled="true" style="opacity:.6;cursor:default">Ders {no+1} yakında →</span>'
    return f'''<!doctype html>
<html lang="tr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Ders {no} · {D["kisa"]}</title>
  <meta name="description" content="Eğitmen rehberi: {esc(D["ozet"])}">
  <link rel="stylesheet" href="../assets/style.css">
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <a class="brand" href="../index.html"><span class="brand-dot"></span>Mobil Uygulamalar</a>
      <nav>
        <a class="btn" href="../index.html">Tüm dersler</a>
        <button class="btn" type="button" data-print>Yazdır</button>
      </nav>
    </div>
  </header>

  <main class="container">
    <p class="eyebrow">Ders {no} · Eğitmen rehberi</p>
    <h1>{D["baslik"]}</h1>
    <p class="lead">{D["ozet"]} Toplam süre: {D.get("sure", "yaklaşık 1 ders saati")}.</p>

{video}
{LEGEND}
    <div class="grid-2">
      <div class="card">
        <h3>Kazanımlar</h3>
        <ul>
{kaz}        </ul>
      </div>
      <div class="card">
        <h3>Ders öncesi hazırlık</h3>
        <ul class="checklist">
{haz}        </ul>
      </div>
    </div>

    <div class="card toc">
      <h3>Ders akışı</h3>
      <ol>
{toc}      </ol>
    </div>

{giris}{govde}{ekler}    <h2>Tekrar soruları</h2>
{tekrar}
    <nav class="pager">
      {prev}
      {nxt}
    </nav>
  </main>

  <footer>Mobil Uygulamalar Dersi · Ders {no} · Eğitmen rehberi</footer>
  <script src="../assets/script.js"></script>
</body>
</html>
'''


def yukle(path):
    d = os.path.dirname(os.path.abspath(path))
    if d not in sys.path:
        sys.path.insert(0, d)
    spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.DERS


if __name__ == '__main__':
    toplam = int(os.environ.get('TOPLAM_DERS', '0'))
    for p in sys.argv[1:]:
        D = yukle(p)
        out = os.path.join(KOK, 'dersler', f'ders-{D["no"]:02d}.html')
        with open(out, 'w', encoding='utf-8') as f:
            f.write(sayfa(D, toplam or D['no']))
        print('yazıldı', out)
