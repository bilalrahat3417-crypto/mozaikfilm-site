# Mozaik Film — mozaikfilm.com.tr site generator.
# Run:  python3 gen.py   → writes index.html and the page folders.
# Works data comes from _refs.py (same archive as bilalrahat.com.tr).
# Instagram: edit IG_POSTS below with the newest post codes, re-run, push.
import json
import os
import _refs as R

BASE = 'https://mozaikfilm.com.tr'
EMAIL = 'info@mozaikfilm.com.tr'
EMAIL2 = 'bilgi@mozaikfilm.com.tr'
PHONE = '0 530 626 43 63'
TEL = '+905306264363'
WA = 'https://wa.me/905306264363?text=' + 'Merhaba%20Mozaik%20Film%2C%20bir%20proje%20hakk%C4%B1nda%20bilgi%20almak%20istiyorum.'
IG = 'https://www.instagram.com/mozaikfilm/'
YT = 'https://www.youtube.com/@mozaikfilm'
V = '3'  # asset version (cache busting)

# newest posts on instagram.com/mozaikfilm (kind, code)
IG_POSTS = [('p', 'DfW7eufx7Xh'), ('reel', 'DfWxFRURPX_'), ('reel', 'DfFmLWQRRHf'),
            ('reel', 'De7P-Blso6y'), ('reel', 'De7GUPIMA6c'), ('reel', 'De4cwlsO4S5')]

C = dict(purple='#6A33A6', yellow='#E8C21A', magenta='#9030B0', teal='#40C0C0', green='#40A060',
         orange='#F07020', blue='#3090C0', pink='#E05080', lime='#90D030', red='#D9457A')

KIND_C = {'corp': C['blue'], 'ad': C['orange'], 'social': C['pink'], 'build': C['yellow'], 'public': C['green'],
          'doc': C['lime'], 'school': C['magenta'], 'cgi': C['purple'], 'drone': C['teal'], 'interview': C['red']}

ADDR_URFA = 'Çamlıyayla Mah. 6033 Sk. No:40, Karaköprü / Şanlıurfa'
ADDR_IST = 'Esenşehir, Kürkçüler Cd. No:25/B, 34776 Ümraniye / İstanbul'
MAP_URFA = 'https://www.google.com/maps/search/?api=1&query=Mozaik+Film+Karak%C3%B6pr%C3%BC+%C5%9Eanl%C4%B1urfa'
MAP_IST = 'https://www.google.com/maps/search/?api=1&query=K%C3%BCrk%C3%A7%C3%BCler+Cd.+No%3A25%2FB+%C3%9Cmraniye+%C4%B0stanbul'

WA_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.6.3-.2.2-.8.8-.8 2s.9 2.4 1 2.5c.1.2 1.8 2.7 4.3 3.8 1.6.7 2.2.7 3 .6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.1-1.2l-.6-.3z"/></svg>'

# ------------------------------------------------------------------ services
SERVICES = [
    # group, id, colour, title, text, items, for whom
    ('plan', 'sosyal-medya', C['purple'], 'Sosyal medya yönetimi',
     'Aylık içerik planı, paylaşım takvimi ve düzenli raporla sayfanız her ay plansız değil, hedefli çalışır.',
     ['İçerik stratejisi ve aylık takvim', 'Post, story ve carousel tasarımı', 'Hesap yönetimi ve mesaj takibi',
      'Rakip ve sektör analizi', 'Aylık performans raporu'],
     'Restoranlar, oteller, okullar, otomotiv bayileri ve yerel markalar'),
    ('plan', 'marka-kimligi', C['red'], 'Marka kimliği ve tasarım',
     'Logodan sosyal medya şablonlarına kadar markanızın her yerde aynı görünmesini sağlayan kurumsal kimlik.',
     ['Logo ve kurumsal kimlik', 'Renk ve tipografi rehberi', 'Sosyal medya şablonları', 'Katalog, menü ve sunum tasarımı'],
     'Yeni açılan işletmeler ve yenilenmek isteyen markalar'),
    ('plan', 'reklam', C['green'], 'Meta ve Google reklamları',
     'Instagram, Facebook ve Google\'da doğru kişiye ölçülebilir bir bütçeyle ulaşan reklam kurulumu ve yönetimi.',
     ['Kampanya kurulumu ve hedefleme', 'Reklam görseli ve videosu', 'Piksel ve dönüşüm takibi',
      'Haftalık optimizasyon', 'Bütçe ve sonuç raporu'],
     'Satışı ve randevuyu artırmak isteyen her işletme'),
    ('prod', 'reels', C['pink'], 'Reels ve kısa video',
     'Telefon ekranı için kurgulanmış, ilk saniyede durduran dikey videolar. Çekimden seslendirmeye kadar.',
     ['Reels, TikTok ve Shorts kurgusu', 'Sunuculu ve röportajlı çekimler', 'Motion grafik ve altyazı',
      'Seslendirme ve müzik'],
     'Her hafta düzenli video paylaşmak isteyen markalar'),
    ('prod', 'film', C['orange'], 'Reklam ve tanıtım filmi',
     'Senaryodan renk düzenine kadar kurumsal tanıtım ve reklam filmleri. İhracat yapan firmalar için Türkçe, İngilizce, Arapça ve Fransızca versiyonlar.',
     ['Senaryo ve storyboard', 'Kurumsal tanıtım filmi', 'Reklam filmi', 'Belgesel ve okul filmleri',
      'Kurgu, renk ve ses', 'Çok dilli versiyonlar'],
     'Fabrikalar, inşaat firmaları, okullar ve kurumlar'),
    ('prod', 'drone', C['teal'], 'Drone ve FPV çekim',
     'Tesisinizi, mekânınızı ya da şantiyenizi havadan veya tek planda içeriden gezen FPV filmler.',
     ['FPV tek plan filmler', 'Havadan tanıtım çekimi', 'İnşaat süreç filmleri', 'Etkinlik ve festival çekimi'],
     'Oteller, restoranlar, fabrikalar ve inşaat projeleri'),
    ('prod', 'fotograf', C['yellow'], 'Ürün ve mekân fotoğrafı',
     'Menü, katalog, e-ticaret ve sosyal medya için stüdyoda ya da yerinde çekilen fotoğraflar.',
     ['Stüdyo ürün fotoğrafı', 'Yemek ve menü fotoğrafı', 'Mekân ve otel fotoğrafı', 'Kurumsal portre'],
     'Restoranlar, e-ticaret markaları ve üreticiler'),
    ('prod', '3d', C['magenta'], '3D modelleme ve CGI',
     'Ürününüzü 3D modelleyip stüdyo kalitesinde render ve animasyona dönüştürüyoruz. Ürün daha üretilmeden reklamı hazır olur.',
     ['Ürün modelleme ve render', '3D ürün ve lansman filmi', 'Patlatılmış görünüm ve teknik anlatım',
      '3D logo animasyonu', 'Reels için CGI içerik'],
     'Üreticiler, kozmetik ve teknoloji markaları'),
    ('dig', 'web', C['blue'], 'Web sitesi ve QR çözümleri',
     'Hızlı açılan, mobil uyumlu web siteleri; restoran ve kafeler için QR menü ve QR satış sayfaları.',
     ['Kurumsal web sitesi', 'QR menü', 'QR satış sayfası', 'Alan adı ve kurumsal e-posta', 'Google Haritalar ve arama görünürlüğü'],
     'Web sitesi olmayan ya da sitesi eskimiş işletmeler'),
]
GROUPS = [
    ('plan', 'Planlıyoruz', 'Ne paylaşılacağına, markanın nasıl görüneceğine ve reklam bütçesinin nereye gideceğine birlikte karar veriyoruz.'),
    ('prod', 'Üretiyoruz', 'Video, fotoğraf, drone ve 3D: içeriğin tamamı kendi ekibimizle, kendi ekipmanımızla çekilir ve kurgulanır.'),
    ('dig', 'Yayınlıyoruz', 'Ürettiğimiz içeriğin buluşacağı web sitesi, QR menü ve satış sayfalarını da biz kuruyoruz.'),
]

STEPS = [
    (C['purple'], 'Tanışma', 'İşletmenizi, hedefinizi ve bütçenizi dinliyoruz. Çoğu zaman bir WhatsApp mesajıyla başlar.'),
    (C['pink'], 'Plan ve senaryo', 'Aylık içerik takvimini ya da filmin senaryosunu yazıp onayınıza sunuyoruz.'),
    (C['orange'], 'Çekim ve üretim', 'Ekibimiz çekimi yapar; kurgu, grafik, seslendirme ve 3D stüdyoda tamamlanır.'),
    (C['green'], 'Yayın ve reklam', 'İçerik paylaşılır, gerekirse Meta ve Google reklamlarıyla doğru kişiye ulaştırılır.'),
    (C['blue'], 'Rapor', 'Ay sonunda neyin işe yaradığını rakamlarla gösterir, bir sonraki ayı buna göre planlarız.'),
]

CGI_LOOPS = [('amber', 'Parfüm şişesi'), ('watch', 'Kol saati'), ('can', 'İçecek kutusu'), ('serum', 'Serum şişesi'),
             ('glass', 'Cam şişe'), ('cream', 'Krem kavanozu'), ('vase', 'Vazo'), ('basin', 'Lavabo'), ('thermos', 'Termos')]


def tr(x):
    return x[1] if isinstance(x, tuple) else x


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


VID = {v['v']: v for v in R.VIDEOS}


def thumb(vid):
    return f'/assets/work/{vid}.jpg'


def work_card(v, note=True):
    name = tr(v['client'])
    kind = R.KIND[v['kind']][1]
    year = R.YEAR.get(v['v'], '')
    kinds = [v['kind']] + (['drone'] if 'drone' in v.get('discs', []) and v['kind'] != 'drone' else []) \
        + (['cgi'] if 'cgi' in v.get('discs', []) and v['kind'] != 'cgi' else [])
    n = f'<p class="note">{esc(tr(v["note"]))}</p>' if note and v.get('note') else ''
    title = f'{name}, {kind.lower()}'
    return f'''<figure class="work" data-k="{' '.join(kinds)}">
  <button class="play" type="button" data-yt="{v['v']}" data-title="{esc(title)}" aria-label="{esc(title)} videosunu oynat"><img src="{thumb(v['v'])}" alt="" loading="lazy" width="960" height="540"></button>
  <figcaption><b>{esc(name)}</b><small><span class="kind" style="--kc:{KIND_C[v['kind']]}"></span>{kind}{', ' + str(year) if year else ''}</small></figcaption>
  {n}
</figure>'''


# ------------------------------------------------------------------ shell
NAV = [('hizmetler', 'Hizmetler'), ('isler', 'İşler'), ('3d', '3D'), ('hakkimizda', 'Hakkımızda'), ('iletisim', 'İletişim')]
PAGE_C = {'home': C['purple'], 'hizmetler': C['pink'], 'isler': C['orange'], '3d': C['magenta'],
          'hakkimizda': C['green'], 'iletisim': C['blue'], '404': C['purple']}


def shell(page, title, desc, body, path):
    nav = ''.join(
        f'<a href="/{k}/"' + (' aria-current="page"' if k == page else '') + f'>{t}</a>' for k, t in NAV)
    canon = BASE + path
    ld = {
        '@context': 'https://schema.org', '@type': 'ProfessionalService', 'name': 'Mozaik Film',
        'alternateName': 'Mozaik Creative Content Agency', 'url': BASE + '/', 'logo': BASE + '/assets/img/icon-512.png',
        'image': BASE + '/assets/img/og.jpg', 'email': EMAIL, 'telephone': TEL, 'foundingDate': '2009',
        'description': 'Şanlıurfa ve İstanbul merkezli creative content agency: reklam ve tanıtım filmi, sosyal medya yönetimi, drone, fotoğraf, 3D modelleme, Meta ve Google reklamları.',
        'address': [
            {'@type': 'PostalAddress', 'streetAddress': 'Çamlıyayla Mah. 6033 Sk. No:40', 'addressLocality': 'Karaköprü',
             'addressRegion': 'Şanlıurfa', 'addressCountry': 'TR'},
            {'@type': 'PostalAddress', 'streetAddress': 'Esenşehir, Kürkçüler Cd. No:25/B', 'addressLocality': 'Ümraniye',
             'addressRegion': 'İstanbul', 'postalCode': '34776', 'addressCountry': 'TR'}],
        'areaServed': ['Şanlıurfa', 'İstanbul', 'Türkiye'],
        'sameAs': [IG, YT],
    }
    stripe = ''.join(f'<i style="--sc:{c}"></i>' for c in list(C.values())[1:] + [C['purple']])
    return f'''<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Mozaik Film">
<meta property="og:locale" content="tr_TR">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{BASE}/assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1B1B22">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..800&display=swap">
<link rel="stylesheet" href="/assets/site.css?v={V}">
<script>try{{if(sessionStorage.getItem('mz')==='1'){{sessionStorage.removeItem('mz');document.documentElement.classList.add('mz-in')}}}}catch(e){{}}</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body style="--c:{PAGE_C[page]}">
<div id="mz" aria-hidden="true"></div>
<a class="skip" href="#main">İçeriğe geç</a>
<header class="top">
  <div class="wrap">
    <a class="brand" href="/" aria-label="Mozaik Film ana sayfa"><img src="/assets/img/logo_beyaz.png" alt="Mozaik Film" width="137" height="40"></a>
    <button class="menu" type="button" aria-expanded="false" aria-controls="nav">Menü</button>
    <nav class="nav" id="nav" aria-label="Ana menü">{nav}<a class="wa" href="{WA}" target="_blank" rel="noopener">WhatsApp</a></nav>
  </div>
</header>
<main id="main">
{body}
</main>
<div class="stripe" aria-hidden="true">{stripe}</div>
<footer class="foot">
  <div class="wrap">
    <div>
      <img src="/assets/img/logo_beyaz_ajans.png" alt="Mozaik Creative Content Agency" width="130" height="38">
      <p>2009'dan beri Şanlıurfa ve İstanbul'dan film, içerik, 3D ve dijital reklam.</p>
    </div>
    <div>
      <h4>Şanlıurfa</h4>
      <p><a href="{MAP_URFA}" target="_blank" rel="noopener">{ADDR_URFA}</a></p>
    </div>
    <div>
      <h4>İstanbul</h4>
      <p><a href="{MAP_IST}" target="_blank" rel="noopener">{ADDR_IST}</a></p>
    </div>
    <div>
      <h4>İletişim</h4>
      <p><a href="tel:{TEL}">{PHONE}</a></p>
      <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <p><a href="mailto:{EMAIL2}">{EMAIL2}</a></p>
      <p><a href="{IG}" target="_blank" rel="noopener">Instagram</a> &nbsp; <a href="{YT}" target="_blank" rel="noopener">YouTube</a></p>
    </div>
    <div class="bar"><span>© 2009–2026 Mozaik Film. Mozaik Creative Content Agency ve Allwise Digital ile aynı çatı altında.</span><a href="https://bilalrahat.com.tr" target="_blank" rel="noopener">Kurucu: Bilal Rahat</a></div>
  </div>
</footer>
<dialog class="lb" id="lb" aria-label="Video"><button class="x" type="button">Kapat</button><div class="frame"></div><div class="cap"></div></dialog>
<script src="/assets/site.js?v={V}" defer></script>
</body>
</html>
'''


# ------------------------------------------------------------------ blocks
def services_list():
    rows = ''
    for g, sid, col, title, text, items, _ in SERVICES:
        lis = ''.join(f'<li>{i}</li>' for i in items[:4])
        rows += f'''<li style="--sc:{col}"><span class="sq" aria-hidden="true"></span>
<h3><a href="/hizmetler/#{sid}">{title}</a></h3><p>{text}</p><ul>{lis}</ul></li>'''
    return f'<ul class="svc">{rows}</ul>'


def steps():
    lis = ''.join(f'<li style="--sc:{c}"><h3>{t}</h3><p>{d}</p></li>' for c, t, d in STEPS)
    return f'<ol class="steps">{lis}</ol>'


def instagram():
    items = ''
    for k, code in IG_POSTS:
        url = f'https://www.instagram.com/{k}/{code}/'
        items += f'''<blockquote class="instagram-media" data-instgrm-permalink="{url}?utm_source=ig_embed" data-instgrm-version="14"><a class="ph" href="{url}" target="_blank" rel="noopener">Instagram'da aç</a></blockquote>'''
    return f'''<section id="ig">
  <div class="wrap">
    <div class="sec-head"><h2>Instagram'da Mozaik</h2><p>Her hafta müşterilerimiz için ürettiğimiz yeni Reels ve görseller <a href="{IG}" target="_blank" rel="noopener">@mozaikfilm</a> hesabında. Son paylaşımlar:</p></div>
    <div class="ig-grid">{items}</div>
    <div class="btns"><a class="btn" href="{IG}" target="_blank" rel="noopener">@mozaikfilm hesabını takip edin</a></div>
  </div>
</section>'''


def cta(h='Projenizi anlatın.', p='Ne yapmak istediğinizi bir mesajla yazın; aynı gün size fikir ve fiyatla dönelim.'):
    return f'''<section class="cta">
  <div class="wrap">
    <h2>{h}</h2>
    <p class="lead" style="margin-top:20px">{p}</p>
    <div class="btns">
      <a class="btn solid" href="{WA}" target="_blank" rel="noopener">{WA_ICON} WhatsApp'tan yazın</a>
      <a class="btn" href="mailto:{EMAIL}">{EMAIL}</a>
      <a class="btn" href="tel:{TEL}">{PHONE}</a>
    </div>
  </div>
</section>'''


def page_hero(title, lead):
    return f'''<section class="page-hero"><div class="wrap"><h1>{title}</h1><p class="lead">{lead}</p></div></section>'''


# ------------------------------------------------------------------ pages
def home():
    pat = ['t', 'e', 'i', 't', 'e',
           'i', 't', 't', 'i', 't',
           'e', 'i', 't', 'e', 'i',
           't', 'i', 'e', 't', 'i',
           'e', 't', 'i', 't', 'e']
    imgs = ['GjtlFSv2N44', 'uEO5Zouc2eI', 'a79fNtnx72c', 'c_exGL46Pzk', 'pdrfnueDpE8', 'thkcmZ0u60o', 'sh00SnhbQCI', 'gI_szqyD9NU']
    tiles = list(C.values())
    cells, ii, ti = '', 0, 0
    for p in pat:
        if p == 'i':
            v = VID[imgs[ii]]; ii += 1
            name = tr(v['client'])
            cells += f'<button type="button" data-yt="{v["v"]}" data-title="{esc(name)}" aria-label="{esc(name)} videosunu oynat"><img src="{thumb(v["v"])}" alt="" width="960" height="540"><span>{esc(name)}</span></button>'
        elif p == 't':
            cells += f'<div class="t" style="--tc:{tiles[(ti * 3) % len(tiles)]}"></div>'; ti += 1
        else:
            cells += '<div class="e"></div>'
    feat = ['y8e8dVpC8Y8', 'HUCT3fpMwro', 'CaEpDxcQTCc', 'JT1DtpHhIiQ', 'SLy5pIf6GoM', '1r3RrJj6mlE']
    works = ''.join(work_card(VID[i]) for i in feat)
    loops = ''.join(
        f'<figure><video data-src="/assets/video/{s}.mp4" poster="/assets/video/{s}.jpg" muted loop playsinline preload="none" aria-label="{t}, 3D ürün animasyonu"></video><figcaption>{t}</figcaption></figure>'
        for s, t in CGI_LOOPS[:3])
    clients = []
    for v in R.VIDEOS:
        n = tr(v['client']).split(' · ')[0]
        if n not in clients and v['kind'] != 'cgi' and 'projesi' not in n and n != 'Mozaik Film':
            clients.append(n)
    for n in ['Erik Otomotiv · Nissan', 'Maharet Restaurant', 'Mutfacto', 'Zarifzade Baklava']:
        if n not in clients:
            clients.append(n)
    cl = ''.join(f'<li>{esc(n)}</li>' for n in clients)
    body = f'''<section class="hero">
  <div class="wrap">
    <div>
      <h1>Her marka bir mozaik. Parçalarını biz üretiyoruz.</h1>
      <p class="lead">Mozaik Film; reklam filmi, sosyal medya içeriği, drone çekimi, 3D modelleme ve Meta ile Google reklamlarını tek ekipte üreten bir creative content agency.</p>
      <div class="btns">
        <a class="btn solid" href="/isler/">İşlerimizi izleyin</a>
        <a class="btn" href="{WA}" target="_blank" rel="noopener">{WA_ICON} WhatsApp'tan yazın</a>
      </div>
      <dl class="facts">
        <div><dt>Kuruluş</dt><dd>2009, Şanlıurfa</dd></div>
        <div><dt>Çalıştığımız firma</dt><dd>500'ü aşkın</dd></div>
        <div><dt>Ofisler</dt><dd>Şanlıurfa ve İstanbul</dd></div>
      </dl>
    </div>
    <div class="mosaic">{cells}</div>
  </div>
</section>

<section style="--c:{C['pink']};padding-top:0">
  <div class="wrap">
    <div class="sec-head"><h2>Neler yapıyoruz</h2><p>Bir creative content agency olarak işi planlamaktan yayınlamaya kadar tek elden yürütüyoruz. Ayrı ayrı ajans, kameraman ve reklamcı aramanıza gerek kalmaz.</p></div>
    {services_list()}
  </div>
</section>

<section style="--c:{C['orange']};padding-top:0">
  <div class="wrap">
    <div class="sec-head"><h2>Seçilmiş işler</h2><p>Fabrikadan restorana, belediyeden National Geographic'e: 15 yılı aşkın sürede çektiğimiz filmlerden birkaçı.</p></div>
    <div class="works">{works}</div>
    <p class="more"><a href="/isler/">Tüm işleri görün ({len(R.VIDEOS)} film)</a></p>
  </div>
</section>

<section style="--c:{C['magenta']};padding-top:0">
  <div class="wrap split">
    <div class="sec-head" style="display:block;margin:0">
      <h2>Ürününüz üretilmeden filmi hazır olsun.</h2>
      <p style="margin-top:20px">3D modelleme ve CGI ile ürününüzü stüdyo ışığında, istediğiniz açıdan ve istediğiniz hareketle gösteriyoruz. Çekim günü, numune ve stüdyo kirası gerekmez.</p>
      <p class="more"><a href="/3d/">3D çalışmalarımız</a></p>
    </div>
    <div class="loops">{loops}</div>
  </div>
</section>

<section class="alt" style="--c:{C['green']}">
  <div class="wrap">
    <div class="sec-head"><h2>Nasıl çalışıyoruz</h2><p>İlk mesajdan ay sonu raporuna kadar her adımda ne olacağını önceden bilirsiniz.</p></div>
    {steps()}
  </div>
</section>

<section class="alt" style="--c:{C['blue']};padding-top:0">
  <div class="wrap">
    <div class="sec-head"><h2>Birlikte çalıştığımız markalar</h2><p>Enerji, sanayi, gıda, inşaat, eğitim, kamu ve restoran sektörlerinden firmalar.</p></div>
    <ul class="clients">{cl}</ul>
  </div>
</section>

{instagram()}
{cta()}'''
    return shell('home', 'Mozaik Film | Creative content agency, reklam filmi ve sosyal medya, Şanlıurfa',
                 "Mozaik Film: 2009'dan beri Şanlıurfa ve İstanbul'dan reklam ve tanıtım filmi, sosyal medya yönetimi, Reels, drone, 3D modelleme, Meta ve Google reklamları.",
                 body, '/')


def hizmetler():
    out = ''
    for gk, gt, gd in GROUPS:
        arts = ''
        for g, sid, col, title, text, items, who in SERVICES:
            if g != gk:
                continue
            lis = ''.join(f'<li>{i}</li>' for i in items)
            arts += f'''<article id="{sid}" style="--sc:{col}">
  <div><h3>{title}</h3><p class="lead" style="margin-top:18px;font-size:18px">{text}</p><p class="for">Kimler için: {who}</p></div>
  <ul>{lis}</ul>
</article>'''
        out += f'''<section class="group" style="padding-bottom:40px">
  <div class="wrap">
    <div class="sec-head"><h2>{gt}</h2><p>{gd}</p></div>
    <div class="svc-full">{arts}</div>
  </div>
</section>'''
    body = page_hero('Planlıyoruz, üretiyoruz, yayınlıyoruz.',
                     'Creative content agency olarak markanızın içeriğini baştan sona tek ekipte yürütüyoruz. İhtiyacınız olan hizmeti tek başına da alabilirsiniz, aylık paket olarak da.') \
        + out + f'''<section class="alt" style="--c:{C['green']}"><div class="wrap"><div class="sec-head"><h2>Nasıl çalışıyoruz</h2><p>Sabit fiyat listemiz yok; her işi ihtiyaca göre planlayıp yazılı teklif veriyoruz.</p></div>{steps()}</div></section>''' \
        + cta('Hangi hizmete ihtiyacınız var?', 'Kısaca anlatın; işinize uygun hizmetleri ve fiyatı içeren teklifi size gönderelim.')
    return shell('hizmetler', 'Hizmetler | Mozaik Film',
                 'Sosyal medya yönetimi, marka kimliği, Meta ve Google reklamları, Reels, reklam ve tanıtım filmi, drone ve FPV, fotoğraf, 3D modelleme, web sitesi ve QR menü.',
                 body, '/hizmetler/')


def isler():
    order = [v for v in R.VIDEOS if v.get('feat')] + [v for v in R.VIDEOS if not v.get('feat')]
    cards = ''.join(work_card(v) for v in order)
    present = []
    for v in R.VIDEOS:
        if v['kind'] not in present:
            present.append(v['kind'])
    if 'drone' not in present:
        present.append('drone')
    flt = '<button type="button" data-k="all" aria-pressed="true">Tümü</button>' + ''.join(
        f'<button type="button" data-k="{k}" aria-pressed="false"><i style="--kc:{KIND_C[k]}"></i>{R.KIND[k][1]}</button>'
        for k in present)
    body = page_hero('Çektiğimiz filmler.',
                     "Kurumsal tanıtım filmlerinden restoran Reels'lerine, havadan inşaat süreçlerinden 3D ürün filmlerine. Videoyu izlemek için görsele tıklayın.") + f'''
<section style="padding-top:0">
  <div class="wrap">
    <div class="filters" role="group" aria-label="Türe göre filtrele">{flt}</div>
    <p class="count" aria-live="polite">{len(order)} iş gösteriliyor</p>
    <div class="works">{cards}</div>
    <p class="more"><a href="{YT}" target="_blank" rel="noopener">YouTube kanalımızda daha fazlası</a></p>
  </div>
</section>
{instagram()}
{cta()}'''
    return shell('isler', 'İşler | Mozaik Film', 'Mozaik Film\'in çektiği reklam filmleri, kurumsal tanıtım filmleri, sosyal medya videoları, drone ve 3D ürün filmleri.',
                 body, '/isler/')


def uc_d():
    loops = ''.join(
        f'<figure><video data-src="/assets/video/{s}.mp4" poster="/assets/video/{s}.jpg" muted loop playsinline preload="none" aria-label="{t}, 3D ürün animasyonu"></video><figcaption>{t}</figcaption></figure>'
        for s, t in CGI_LOOPS)
    cgi = [v for v in R.VIDEOS if v['kind'] == 'cgi' or 'cgi' in v.get('discs', [])]
    cards = ''.join(work_card(v) for v in cgi)
    svc = [s for s in SERVICES if s[1] == '3d'][0]
    lis = ''.join(f'<li>{i}</li>' for i in svc[5])
    body = page_hero('3D modelleme ve CGI.',
                     'Ürününüzü bilgisayarda birebir modelleyip ışığını, malzemesini ve hareketini biz kuruyoruz. Sonuç: çekimi mümkün olmayan açılar, kusursuz yüzeyler ve her mecraya uyan videolar.') + f'''
<section style="padding-top:0">
  <div class="wrap">
    <div class="loops wide">{loops}</div>
    <p class="small mute" style="margin-top:16px">Tümü stüdyomuzda modellenip render edilmiş ürün çalışmaları.</p>
  </div>
</section>
<section style="padding-top:0">
  <div class="wrap split">
    <div class="sec-head" style="display:block;margin:0"><h2>Neler üretiyoruz</h2><p style="margin-top:20px">{svc[4]}</p></div>
    <div class="svc-full"><article style="--sc:{svc[2]};grid-template-columns:1fr;padding:0;border:0"><ul>{lis}</ul></article></div>
  </div>
</section>
<section style="padding-top:0">
  <div class="wrap">
    <div class="sec-head"><h2>3D ürün filmleri</h2><p>Müşterilerimiz için hazırladığımız lansman ve tanıtım filmleri.</p></div>
    <div class="works big">{cards}</div>
  </div>
</section>
{cta('Ürününüzü 3D görelim.', 'Ürün fotoğrafını ya da teknik çizimini gönderin; nasıl bir 3D film çıkacağını ve fiyatını söyleyelim.')}'''
    return shell('3d', '3D modelleme ve CGI ürün filmleri | Mozaik Film',
                 '3D ürün modelleme, render, CGI ürün animasyonu, patlatılmış görünüm ve 3D logo animasyonu. Mozaik Film, Şanlıurfa ve İstanbul.',
                 body, '/3d/')


def hakkimizda():
    tl = [
        (C['purple'], '2007', 'Bilal Rahat, babasının prodüksiyon ajansı Objectif Ajans\'ta prodüksiyon asistanı olarak sete çıkıyor.'),
        (C['orange'], '2009', 'Mozaik Film Şanlıurfa\'da kuruluyor. Instagram yoktu; televizyon reklamları, gazete ilanları ve tanıtım filmleri vardı.'),
        (C['teal'], '2018', 'National Geographic ve New York Times için Şanlıurfa\'da belgesel prodüksiyon; Uluyıl İnşaat\'ın Türkiye genelindeki projeleri için havadan süreç filmleri.'),
        (C['pink'], '2020\'ler', 'Sosyal medya içerik üretimi, Meta ve Google reklam yönetimi ve 3D ürün filmleri hizmetlerimize ekleniyor.'),
        (C['green'], 'Bugün', 'Şanlıurfa ve İstanbul ofislerinde 10\'u aşkın kişilik ekip; Türkiye\'nin yanı sıra Suudi Arabistan, Almanya, Avusturya ve Dubai\'deki firmalar için üretim.'),
    ]
    tli = ''.join(f'<li style="--sc:{c}"><b>{y}</b><p>{t}</p></li>' for c, y, t in tl)
    trio = [
        (C['orange'], 'Mozaik Film', 'Reklam ve tanıtım filmi prodüksiyonu, drone ve fotoğraf.'),
        (C['purple'], 'Mozaik Creative Content Agency', 'Sosyal medya yönetimi, grafik tasarım, motion grafik ve video içerik.'),
        (C['blue'], 'Allwise Digital', 'Dijital pazarlama, reklam yönetimi ve yazılım çözümleri. <a href="https://allwisedigital.com" target="_blank" rel="noopener">allwisedigital.com</a>'),
    ]
    tri = ''.join(f'<div style="--sc:{c}"><h3>{h}</h3><p>{p}</p></div>' for c, h, p in trio)
    body = page_hero('Biz başladığımızda Instagram yoktu.',
                     'Televizyon vardı, gazete vardı, tanıtım filmleri vardı. Şimdi sosyal medya var. 2009\'dan beri değişen her mecrada Şanlıurfa\'nın ve Türkiye\'nin markalarına içerik üretiyoruz.') + f'''
<section style="padding-top:0">
  <div class="wrap split" style="align-items:start">
    <div class="sec-head" style="display:block;margin:0"><h2>15 yılı aşkın hikâye</h2><p style="margin-top:20px">500\'ü aşkın firma, yüzlerce film ve binlerce sosyal medya içeriği. Kamerayı da, kurguyu da, reklam panelini de aynı ekip yönetiyor.</p></div>
    <ol class="timeline">{tli}</ol>
  </div>
</section>
<section style="padding-top:0">
  <div class="wrap">
    <div class="sec-head"><h2>Aynı çatı altında üç firma</h2><p>İşin türüne göre doğru ekip devreye girer; siz tek bir muhatapla çalışırsınız.</p></div>
    <div class="trio">{tri}</div>
  </div>
</section>
<section style="padding-top:0">
  <div class="wrap split">
    <div class="sec-head" style="display:block;margin:0"><h2>Kurucu</h2></div>
    <div><p class="lead"><strong>Bilal Rahat</strong>, Mozaik Film\'in kurucusu, içerik yapımcısı ve görüntü yönetmeni. Reklam filmi, FPV drone ve 3D ürün filmleri üzerine çalışıyor.</p>
    <p class="more"><a href="https://bilalrahat.com.tr" target="_blank" rel="noopener">bilalrahat.com.tr</a></p></div>
  </div>
</section>
{cta()}'''
    return shell('hakkimizda', 'Hakkımızda | Mozaik Film', "Mozaik Film 2009'da Şanlıurfa'da kuruldu. Şanlıurfa ve İstanbul ofisleriyle 500'ü aşkın firmaya film ve içerik üretti.",
                 body, '/hakkimizda/')


def iletisim():
    body = page_hero('Bize ulaşın.', 'En hızlı yol WhatsApp. Projenizi birkaç cümleyle yazın, aynı gün dönüş yapalım.') + f'''
<section style="padding-top:0">
  <div class="wrap">
    <div class="btns" style="margin:0 0 40px">
      <a class="btn solid" href="{WA}" target="_blank" rel="noopener">{WA_ICON} WhatsApp'tan yazın</a>
      <a class="btn" href="tel:{TEL}">Arayın: {PHONE}</a>
    </div>
    <div class="contact">
      <div style="--sc:{C['purple']}"><h3>E-posta</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p><p><a href="mailto:{EMAIL2}">{EMAIL2}</a></p><p class="mute small">Teklif ve iş birlikleri için.</p></div>
      <div style="--sc:{C['pink']}"><h3>Sosyal medya</h3><p><a href="{IG}" target="_blank" rel="noopener">Instagram: @mozaikfilm</a></p><p><a href="{YT}" target="_blank" rel="noopener">YouTube: @mozaikfilm</a></p></div>
      <div style="--sc:{C['orange']}"><h3>Şanlıurfa ofisi</h3><p>{ADDR_URFA}</p><p><a href="{MAP_URFA}" target="_blank" rel="noopener">Haritada aç</a></p></div>
      <div style="--sc:{C['blue']}"><h3>İstanbul ofisi</h3><p>{ADDR_IST}</p><p><a href="{MAP_IST}" target="_blank" rel="noopener">Haritada aç</a></p></div>
    </div>
  </div>
</section>
{instagram()}'''
    return shell('iletisim', 'İletişim | Mozaik Film', f'Mozaik Film iletişim: {PHONE}, {EMAIL}. Şanlıurfa Karaköprü ve İstanbul Ümraniye ofisleri.',
                 body, '/iletisim/')


def notfound():
    body = page_hero('Bu sayfa yok.', 'Adres değişmiş ya da yanlış yazılmış olabilir.') + \
        '<section style="padding-top:0"><div class="wrap"><div class="btns" style="margin:0"><a class="btn solid" href="/">Ana sayfaya dönün</a><a class="btn" href="/isler/">İşlerimize bakın</a></div></div></section>'
    return shell('404', 'Sayfa bulunamadı | Mozaik Film', 'Aradığınız sayfa bulunamadı.', body, '/404.html')


PAGES = {'': home, 'hizmetler': hizmetler, 'isler': isler, '3d': uc_d, 'hakkimizda': hakkimizda, 'iletisim': iletisim}

for slug, fn in PAGES.items():
    d = slug or '.'
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(fn())
open('404.html', 'w', encoding='utf-8').write(notfound())

urls = ''.join(f'<url><loc>{BASE}/{s + "/" if s else ""}</loc></url>' for s in PAGES)
open('sitemap.xml', 'w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
open('robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n')
open('CNAME', 'w').write('mozaikfilm.com.tr\n')
open('.nojekyll', 'w').write('')
print('ok')
