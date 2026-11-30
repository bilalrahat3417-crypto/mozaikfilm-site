# Mozaik Film — mozaikfilm.com.tr site generator (Turkish at /, English at /en/, Arabic at /ar/).
# Run:  python3 gen.py   → writes every page in all three languages.
# Works data comes from _refs.py (same archive as bilalrahat.com.tr; it already holds en/tr/ar texts).
# English and Arabic texts: _i18n.py. Turkish texts: this file and _services.py.
# Instagram: edit IG_POSTS below with the newest post codes, re-run, push.
import json
import os
from urllib.parse import quote
import _refs as R
from _i18n import LANGS, LANG_SHORT, LANG_NAME, LOCALE, REF_IDX, UI as UI_I18N, SVC as SVC_I18N

BASE = 'https://mozaikfilm.com.tr'
EMAIL = 'info@mozaikfilm.com.tr'
EMAIL2 = 'bilgi@mozaikfilm.com.tr'
PHONE = '0 530 626 43 63'
PHONE_INTL = '+90 530 626 43 63'
TEL = '+905306264363'
IG = 'https://www.instagram.com/mozaikfilm/'
YT = 'https://www.youtube.com/@mozaikfilm'
V = '15'  # asset version (cache busting)

# newest posts on instagram.com/mozaikfilm (kind, code)
IG_POSTS = [('p', 'DfW7eufx7Xh'), ('reel', 'DfWxFRURPX_'), ('reel', 'DfFmLWQRRHf'),
            ('reel', 'De7P-Blso6y'), ('reel', 'De7GUPIMA6c'), ('reel', 'De4cwlsO4S5')]

C = dict(purple='#6A33A6', yellow='#E8C21A', magenta='#9030B0', teal='#40C0C0', green='#40A060',
         orange='#F07020', blue='#3090C0', pink='#E05080', lime='#90D030', red='#D9457A')

KIND_C = {'corp': C['blue'], 'ad': C['orange'], 'social': C['pink'], 'build': C['yellow'], 'public': C['green'],
          'doc': C['lime'], 'school': C['magenta'], 'cgi': C['purple'], 'drone': C['teal'], 'interview': C['red']}

MAP_URFA = 'https://www.google.com/maps/search/?api=1&query=Mozaik+Film+Karak%C3%B6pr%C3%BC+%C5%9Eanl%C4%B1urfa'
MAP_IST = 'https://www.google.com/maps/search/?api=1&query=K%C3%BCrk%C3%A7%C3%BCler+Cd.+No%3A25%2FB+%C3%9Cmraniye+%C4%B0stanbul'

WA_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.6.3-.2.2-.8.8-.8 2s.9 2.4 1 2.5c.1.2 1.8 2.7 4.3 3.8 1.6.7 2.2.7 3 .6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.1-1.2l-.6-.3z"/></svg>'

# ------------------------------------------------------------------ Turkish texts
from _services import SERVICES as SERVICES_TR, GROUPS as GROUPS_TR

UI_TR = dict(
    nav=[('hizmetler', 'Tüm hizmetler'), ('isler', 'İşler'), ('hakkimizda', 'Hakkımızda'), ('iletisim', 'İletişim')],
    skip='İçeriğe geç', menu='Menü', close='Kapat', home_label='Mozaik Film ana sayfa', main_menu='Ana menü',
    services_nav='Hizmetler', video='Video', count='{n} iş gösteriliyor',
    foot_tag="2009'dan beri Şanlıurfa ve İstanbul'dan film, içerik, 3D ve dijital reklam.",
    urfa='Şanlıurfa', ist='İstanbul', contact='İletişim',
    bar='© 2009–2026 Mozaik Film. Mozaik Creative Content Agency ve Allwise Digital ile aynı çatı altında.',
    founder='Kurucu: Bilal Rahat',
    wa_text='Merhaba Mozaik Film, bir proje hakkında bilgi almak istiyorum.',
    wa_for='Merhaba Mozaik Film, {t} hakkında bilgi almak istiyorum.',
    wa_btn="WhatsApp'tan yazın", quote_btn='Teklif isteyin',
    play='{t} videosunu oynat', open_ig="Instagram'da aç",
    ig_h="Instagram'da Mozaik",
    ig_p='Her hafta müşterilerimiz için ürettiğimiz yeni Reels ve görseller <a href="{ig}" target="_blank" rel="noopener">@mozaikfilm</a> hesabında. Son paylaşımlar:',
    ig_btn='@mozaikfilm hesabını takip edin',
    cta_h='Projenizi anlatın.',
    cta_p='Ne yapmak istediğinizi bir mesajla yazın; aynı gün size fikir ve fiyatla dönelim.',
    hero_alt='Mozaik Film logosu: çektiğimiz filmlerden binlerce kareyle döşenmiş bir mozaik',
    hero_h='Her marka bir mozaik. Parçalarını biz üretiyoruz.',
    hero_p='Mozaik Film; reklam filmi, sosyal medya içeriği, drone çekimi, 3D modelleme ve Meta ile Google reklamlarını tek ekipte üreten bir creative content agency. Yukarıdaki logonun her taşı, çektiğimiz bir filmden bir kare.',
    btn_work='İşlerimizi izleyin',
    facts=[('Kuruluş', '2009, Şanlıurfa'), ('Çalıştığımız firma', "500'ü aşkın"), ('Ofisler', 'Şanlıurfa ve İstanbul')],
    what_h='Neler yapıyoruz',
    what_p='Bir creative content agency olarak işi planlamaktan yayınlamaya kadar tek elden yürütüyoruz. Ayrı ayrı ajans, kameraman ve reklamcı aramanıza gerek kalmaz.',
    sel_h='Seçilmiş işler',
    sel_p="Fabrikadan restorana, belediyeden National Geographic'e: 15 yılı aşkın sürede çektiğimiz filmlerden birkaçı.",
    all_work='Tüm işleri görün ({n} film)',
    cgi_h='Ürününüz üretilmeden filmi hazır olsun.',
    cgi_p='3D modelleme ve CGI ile ürününüzü stüdyo ışığında, istediğiniz açıdan ve istediğiniz hareketle gösteriyoruz. Çekim günü, numune ve stüdyo kirası gerekmez.',
    cgi_more='3D modelleme sayfası', cgi_alt='{t}, 3D ürün animasyonu',
    how_h='Nasıl çalışıyoruz', how_p='İlk mesajdan ay sonu raporuna kadar her adımda ne olacağını önceden bilirsiniz.',
    how_p2='Sabit fiyat listemiz yok; her işi ihtiyaca göre planlayıp yazılı teklif veriyoruz.',
    how_p3='İlk mesajdan teslime kadar her adımda ne olacağını önceden bilirsiniz.',
    cl_h='Birlikte çalıştığımız markalar', cl_p='Enerji, sanayi, gıda, inşaat, eğitim, kamu ve restoran sektörlerinden firmalar.',
    home_title='Mozaik Film | Creative content agency, reklam filmi ve sosyal medya, Şanlıurfa',
    home_desc="Mozaik Film: 2009'dan beri Şanlıurfa ve İstanbul'dan reklam ve tanıtım filmi, sosyal medya yönetimi, Reels, drone, 3D modelleme, Meta ve Google reklamları.",
    svc_hero_h='Planlıyoruz, üretiyoruz, yayınlıyoruz.',
    svc_hero_p='Creative content agency olarak markanızın içeriğini baştan sona tek ekipte yürütüyoruz. İhtiyacınız olan hizmeti tek başına da alabilirsiniz, aylık paket olarak da.',
    for_who='Kimler için', go_page='{t} sayfasına gidin',
    svc_cta_h='Hangi hizmete ihtiyacınız var?', svc_cta_p='Kısaca anlatın; işinize uygun hizmetleri ve fiyatı içeren teklifi size gönderelim.',
    svc_title='Hizmetler | Mozaik Film',
    svc_desc='Sosyal medya yönetimi, kurumsal kimlik, Meta ve Google reklamları, Reels, kurumsal tanıtım ve reklam filmi, drone ve FPV, fotoğraf, 3D modelleme, promosyon ürünleri, açılış organizasyonları, web sitesi, Google SEO ve QR menü.',
    work_h='Çektiğimiz filmler.', work_p="Kurumsal tanıtım filmlerinden restoran Reels'lerine, havadan inşaat süreçlerinden 3D ürün filmlerine. Videoyu izlemek için görsele tıklayın.",
    all='Tümü', filter='Türe göre filtrele', yt_more='YouTube kanalımızda daha fazlası',
    work_title='İşler | Mozaik Film', work_desc="Mozaik Film'in çektiği reklam filmleri, kurumsal tanıtım filmleri, sosyal medya videoları, drone ve 3D ürün filmleri.",
    crumb='Hizmetler', incl_h='Neler dahil', area_h='Bu alandaki işlerimiz', area_p='Videoyu izlemek için görsele tıklayın.',
    see_all='Tüm işleri görün', faq_h='Sık sorulanlar', others_h='Diğer hizmetlerimiz',
    others_p='Çoğu müşterimiz birkaç hizmeti birlikte alıyor; hepsi aynı ekipten çıkıyor.',
    svc_cta='{t} için teklif alın.', svc_cta2='Ne istediğinizi birkaç cümleyle yazın; aynı gün size fikir ve fiyatla dönelim.',
    loops_note='Tümü stüdyomuzda modellenip render edilmiş ürün çalışmaları.',
    call='Arayın', about_title='Hakkımızda | Mozaik Film',
    about_desc="Mozaik Film 2009'da Şanlıurfa'da kuruldu. Şanlıurfa ve İstanbul ofisleriyle 500'ü aşkın firmaya film ve içerik üretti.",
    about_h='Biz başladığımızda Instagram yoktu.',
    about_p="Televizyon vardı, gazete vardı, tanıtım filmleri vardı. Şimdi sosyal medya var. 2009'dan beri değişen her mecrada Şanlıurfa'nın ve Türkiye'nin markalarına içerik üretiyoruz.",
    story_h='15 yılı aşkın hikâye',
    story_p="500'ü aşkın firma, yüzlerce film ve binlerce sosyal medya içeriği. Kamerayı da, kurguyu da, reklam panelini de aynı ekip yönetiyor.",
    tl=[('2007', "Bilal Rahat, babasının prodüksiyon ajansı Objectif Ajans'ta prodüksiyon asistanı olarak sete çıkıyor."),
        ('2009', "Mozaik Film Şanlıurfa'da kuruluyor. Instagram yoktu; televizyon reklamları, gazete ilanları ve tanıtım filmleri vardı."),
        ('2018', "National Geographic ve New York Times için Şanlıurfa'da belgesel prodüksiyon; Uluyıl İnşaat'ın Türkiye genelindeki projeleri için havadan süreç filmleri."),
        ("2020'ler", 'Sosyal medya içerik üretimi, Meta ve Google reklam yönetimi ve 3D ürün filmleri hizmetlerimize ekleniyor.'),
        ('Bugün', "Şanlıurfa ve İstanbul ofislerinde 10'u aşkın kişilik ekip; Türkiye'nin yanı sıra Suudi Arabistan, Almanya, Avusturya ve Dubai'deki firmalar için üretim.")],
    trio_h='Aynı çatı altında üç firma', trio_p='İşin türüne göre doğru ekip devreye girer; siz tek bir muhatapla çalışırsınız.',
    trio=[('Mozaik Film', 'Reklam ve tanıtım filmi prodüksiyonu, drone ve fotoğraf.'),
          ('Mozaik Creative Content Agency', 'Sosyal medya yönetimi, grafik tasarım, motion grafik ve video içerik.'),
          ('Allwise Digital', 'Dijital pazarlama, reklam yönetimi ve yazılım çözümleri. <a href="https://allwisedigital.com" target="_blank" rel="noopener">allwisedigital.com</a>')],
    founder_h='Kurucu',
    founder_p="<strong>Bilal Rahat</strong>, Mozaik Film'in kurucusu, içerik yapımcısı ve görüntü yönetmeni. Reklam filmi, FPV drone ve 3D ürün filmleri üzerine çalışıyor.",
    contact_title='İletişim | Mozaik Film',
    contact_desc=f'Mozaik Film iletişim: {PHONE}, {EMAIL}. Şanlıurfa Karaköprü ve İstanbul Ümraniye ofisleri.',
    contact_h='Bize ulaşın.', contact_p='En hızlı yol WhatsApp. Projenizi birkaç cümleyle yazın, aynı gün dönüş yapalım.',
    email='E-posta', email_note='Teklif ve iş birlikleri için.', social='Sosyal medya',
    urfa_off='Şanlıurfa ofisi', ist_off='İstanbul ofisi', map='Haritada aç',
    nf_title='Sayfa bulunamadı | Mozaik Film', nf_h='Bu sayfa yok.', nf_p='Adres değişmiş ya da yanlış yazılmış olabilir.',
    nf_home='Ana sayfaya dönün', nf_work='İşlerimize bakın',
    lang_label='Dil',
    groups={k: (t, d) for k, t, d in GROUPS_TR},
    steps=[('Tanışma', 'İşletmenizi, hedefinizi ve bütçenizi dinliyoruz. Çoğu zaman bir WhatsApp mesajıyla başlar.'),
           ('Plan ve senaryo', 'Aylık içerik takvimini ya da filmin senaryosunu yazıp onayınıza sunuyoruz.'),
           ('Çekim ve üretim', 'Ekibimiz çekimi yapar; kurgu, grafik, seslendirme ve 3D stüdyoda tamamlanır.'),
           ('Yayın ve reklam', 'İçerik paylaşılır, gerekirse Meta ve Google reklamlarıyla doğru kişiye ulaştırılır.'),
           ('Rapor', 'Ay sonunda neyin işe yaradığını rakamlarla gösterir, bir sonraki ayı buna göre planlarız.')],
    loops=['Parfüm şişesi', 'Kol saati', 'İçecek kutusu', 'Serum şişesi', 'Cam şişe', 'Krem kavanozu', 'Vazo', 'Lavabo', 'Termos'],
    addr_urfa='Çamlıyayla Mah. 6033 Sk. No:40, Karaköprü / Şanlıurfa',
    addr_ist='Esenşehir, Kürkçüler Cd. No:25/B, 34776 Ümraniye / İstanbul',
)
UI = dict(UI_I18N, tr=UI_TR)

STEP_C = [C['purple'], C['pink'], C['orange'], C['green'], C['blue']]
TL_C = [C['purple'], C['orange'], C['teal'], C['pink'], C['green']]
TRIO_C = [C['orange'], C['purple'], C['blue']]
CGI_LOOPS = ['amber', 'watch', 'can', 'serum', 'glass', 'cream', 'vase', 'basin', 'thermos']

# URL slugs per language. Turkish slugs are the site's original ones.
EN_SLUG = {'hizmetler': 'services', 'isler': 'work', 'hakkimizda': 'about', 'iletisim': 'contact',
           'sosyal-medya': 'social-media', 'kurumsal-kimlik': 'corporate-identity', 'dijital-reklam': 'digital-ads',
           'kurumsal-tanitim': 'corporate-film', 'reklam-filmi': 'commercials', 'reels': 'reels', 'drone': 'drone',
           'fotograf': 'photography', '3d': '3d', 'promosyon-urunleri': 'promotional-products',
           'acilis-organizasyonu': 'opening-events', 'web-sitesi': 'websites', 'google-seo': 'google-seo', 'qr-menu': 'qr-menu'}
PREFIX = {'tr': '', 'en': '/en', 'ar': '/ar'}

L = 'tr'   # current language while generating


def T(k):
    return UI[L][k]


def url(key='', lang=None):
    lang = lang or L
    if not key:
        return PREFIX[lang] + '/'
    return f"{PREFIX[lang]}/{key if lang == 'tr' else EN_SLUG[key]}/"


def services():
    if L == 'tr':
        out = SERVICES_TR
    else:
        out = []
        for x in SERVICES_TR:
            y = dict(x)
            y.update(SVC_I18N[x['slug']][L])
            y['faq'] = list(y['faq']) + [UI[L]['price']]
            out.append(y)
    return out


def ref(x):
    return x[REF_IDX[L]] if isinstance(x, tuple) else x


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def wa(text=None):
    return 'https://wa.me/905306264363?text=' + quote(text or T('wa_text'))


def phone():
    return PHONE if L == 'tr' else PHONE_INTL


VID = {v['v']: v for v in R.VIDEOS}


def thumb(vid):
    return f'/assets/work/{vid}.jpg'


def kind_name(k):
    return R.KIND[k][REF_IDX[L]]


def work_card(v, note=True):
    name = ref(v['client'])
    kind = kind_name(v['kind'])
    year = R.YEAR.get(v['v'], '')
    kinds = [v['kind']] + (['drone'] if 'drone' in v.get('discs', []) and v['kind'] != 'drone' else []) \
        + (['cgi'] if 'cgi' in v.get('discs', []) and v['kind'] != 'cgi' else [])
    n = f'<p class="note">{esc(ref(v["note"]))}</p>' if note and v.get('note') else ''
    title = f'{name}, {kind.lower() if L != "ar" else kind}'
    return f'''<figure class="work" data-k="{' '.join(kinds)}">
  <button class="play" type="button" data-yt="{v['v']}" data-title="{esc(title)}" aria-label="{esc(T('play').format(t=title))}"><img src="{thumb(v['v'])}" alt="" loading="lazy" width="960" height="540"></button>
  <figcaption><b>{esc(name)}</b><small><span class="kind" style="--kc:{KIND_C[v['kind']]}"></span>{kind}{', ' + str(year) if year else ''}</small></figcaption>
  {n}
</figure>'''


def page_color(page):
    pc = {'home': C['purple'], 'hizmetler': C['pink'], 'isler': C['orange'],
          'hakkimizda': C['green'], 'iletisim': C['blue'], '404': C['purple']}
    pc.update({x['slug']: x['c'] for x in SERVICES_TR})
    return pc[page]


def shell(page, title, desc, body, key):
    """key: page key used for url() ('' = home, None = 404)."""
    svcs = services()
    nav = ''.join(
        f'<a href="{url(k)}"' + (' aria-current="page"' if k == page else '') + f'>{t}</a>' for k, t in T('nav'))
    snav = ''.join(
        f'<a href="{url(x["slug"])}" style="--sc:{x["c"]}"' + (' aria-current="page"' if x['slug'] == page else '') +
        f'><i></i>{x["short"]}</a>' for x in svcs)
    langs = ''
    for lg in LANGS:
        href = url(key, lg) if key is not None else url('', lg)
        cur = ' aria-current="true"' if lg == L else ''
        langs += f'<a href="{href}" hreflang="{lg}" lang="{lg}" title="{LANG_NAME[lg]}"{cur}>{LANG_SHORT[lg]}</a>'
    alts = ''
    if key is not None:
        alts = ''.join(f'<link rel="alternate" hreflang="{lg}" href="{BASE}{url(key, lg)}">' for lg in LANGS) + \
            f'<link rel="alternate" hreflang="x-default" href="{BASE}{url(key, "en")}">'
    canon = BASE + (url(key) if key is not None else '/404.html')
    ld = {
        '@context': 'https://schema.org', '@type': 'ProfessionalService', 'name': 'Mozaik Film',
        'alternateName': 'Mozaik Creative Content Agency', 'url': BASE + '/', 'logo': BASE + '/assets/img/icon-512.png',
        'image': BASE + '/assets/img/og.jpg', 'email': EMAIL, 'telephone': TEL, 'foundingDate': '2009',
        'description': desc,
        'address': [
            {'@type': 'PostalAddress', 'streetAddress': 'Çamlıyayla Mah. 6033 Sk. No:40', 'addressLocality': 'Karaköprü',
             'addressRegion': 'Şanlıurfa', 'addressCountry': 'TR'},
            {'@type': 'PostalAddress', 'streetAddress': 'Esenşehir, Kürkçüler Cd. No:25/B', 'addressLocality': 'Ümraniye',
             'addressRegion': 'İstanbul', 'postalCode': '34776', 'addressCountry': 'TR'}],
        'areaServed': ['Şanlıurfa', 'İstanbul', 'Türkiye'] if L == 'tr' else ['Turkey', 'Saudi Arabia', 'United Arab Emirates', 'Qatar', 'Europe'],
        'knowsLanguage': ['tr', 'en', 'ar'],
        'sameAs': [IG, YT],
    }
    stripe = ''.join(f'<i style="--sc:{c}"></i>' for c in list(C.values())[1:] + [C['purple']])
    rtl = ' dir="rtl"' if L == 'ar' else ''
    font = 'family=Archivo:wdth,wght@100..125,400..800' + ('&family=Noto+Kufi+Arabic:wght@400..800' if L == 'ar' else '')
    return f'''<!doctype html>
<html lang="{L}"{rtl} data-menu="{T('menu')}" data-close="{T('close')}" data-count="{T('count')}" data-play="{T('play')}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
{alts}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Mozaik Film">
<meta property="og:locale" content="{LOCALE[L]}">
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
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{font}&display=swap">
<link rel="stylesheet" href="/assets/site.css?v={V}">
<script>try{{if(sessionStorage.getItem('mz')==='1'){{sessionStorage.removeItem('mz');var d=document.documentElement;d.classList.add('mz-in');d.style.setProperty('--mzph',-(Date.now()%900)+'ms')}}}}catch(e){{}}</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body style="--c:{page_color(page)}">
<div id="mz" aria-hidden="true"></div>
<a class="skip" href="#main">{T('skip')}</a>
<header class="top">
  <div class="wrap">
    <a class="brand" href="{url('')}" aria-label="{T('home_label')}"><img src="/assets/img/logo_beyaz.png" alt="Mozaik Film" width="137" height="40"></a>
    <nav class="lang" aria-label="{T('lang_label')}">{langs}</nav>
    <button class="menu" type="button" aria-expanded="false" aria-controls="nav">{T('menu')}</button>
    <nav class="nav" id="nav" aria-label="{T('main_menu')}">{nav}<a class="tel" href="tel:{TEL}" dir="ltr">{phone()}</a><a class="wa" href="{wa()}" target="_blank" rel="noopener">WhatsApp</a></nav>
  </div>
  <nav class="snav" aria-label="{T('services_nav')}"><div class="wrap">{snav}</div></nav>
</header>
<main id="main">
{body}
</main>
<div class="stripe" aria-hidden="true">{stripe}</div>
<footer class="foot">
  <div class="wrap">
    <div>
      <img src="/assets/img/logo_beyaz_ajans.png" alt="Mozaik Creative Content Agency" width="130" height="38">
      <p>{T('foot_tag')}</p>
    </div>
    <div>
      <h4>{T('urfa')}</h4>
      <p><a href="{MAP_URFA}" target="_blank" rel="noopener">{T('addr_urfa')}</a></p>
    </div>
    <div>
      <h4>{T('ist')}</h4>
      <p><a href="{MAP_IST}" target="_blank" rel="noopener">{T('addr_ist')}</a></p>
    </div>
    <div>
      <h4>{T('contact')}</h4>
      <p><a href="tel:{TEL}" dir="ltr">{phone()}</a></p>
      <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <p><a href="mailto:{EMAIL2}">{EMAIL2}</a></p>
      <p><a href="{IG}" target="_blank" rel="noopener">Instagram</a> &nbsp; <a href="{YT}" target="_blank" rel="noopener">YouTube</a></p>
    </div>
    <div class="bar"><span>{T('bar')}</span><a href="https://bilalrahat.com.tr" target="_blank" rel="noopener">{T('founder')}</a></div>
  </div>
</footer>
<dialog class="lb" id="lb" aria-label="{T('video')}"><button class="x" type="button">{T('close')}</button><div class="frame"></div><div class="cap"></div></dialog>
<script src="/assets/site.js?v={V}" defer></script>
</body>
</html>
'''


# ------------------------------------------------------------------ blocks
def services_list():
    rows = ''
    for x in services():
        lis = ''.join(f'<li>{i}</li>' for i in x['items'][:4])
        rows += f'''<li style="--sc:{x['c']}"><span class="sq" aria-hidden="true"></span>
<h3><a href="{url(x['slug'])}">{x['title']}</a></h3><p>{x['text']}</p><ul>{lis}</ul></li>'''
    return f'<ul class="svc">{rows}</ul>'


def steps():
    lis = ''.join(f'<li style="--sc:{c}"><h3>{t}</h3><p>{d}</p></li>' for c, (t, d) in zip(STEP_C, T('steps')))
    return f'<ol class="steps">{lis}</ol>'


def instagram():
    items = ''
    for k, code in IG_POSTS:
        u = f'https://www.instagram.com/{k}/{code}/'
        items += f'''<blockquote class="instagram-media" data-instgrm-permalink="{u}?utm_source=ig_embed" data-instgrm-version="14"><a class="ph" href="{u}" target="_blank" rel="noopener">{T('open_ig')}</a></blockquote>'''
    return f'''<section id="ig">
  <div class="wrap">
    <div class="sec-head"><h2>{T('ig_h')}</h2><p>{T('ig_p').format(ig=IG)}</p></div>
    <div class="ig-grid">{items}</div>
    <div class="btns"><a class="btn" href="{IG}" target="_blank" rel="noopener">{T('ig_btn')}</a></div>
  </div>
</section>'''


def cta(h=None, p=None, w=None):
    w = w or wa()
    return f'''<section class="cta">
  <div class="wrap">
    <h2>{h or T('cta_h')}</h2>
    <p class="lead" style="margin-top:20px">{p or T('cta_p')}</p>
    <div class="btns">
      <a class="btn solid" href="{w}" target="_blank" rel="noopener">{WA_ICON} {T('wa_btn')}</a>
      <a class="btn" href="mailto:{EMAIL}">{EMAIL}</a>
      <a class="btn" href="tel:{TEL}" dir="ltr">{phone()}</a>
    </div>
  </div>
</section>'''


def page_hero(title, lead):
    return f'''<section class="page-hero"><div class="wrap"><h1>{title}</h1><p class="lead">{lead}</p></div></section>'''


def loop_figs(n=None):
    names = T('loops')
    return ''.join(
        f'<figure><video data-src="/assets/video/{s}.mp4" poster="/assets/video/{s}.jpg" muted loop playsinline preload="none" aria-label="{esc(T("cgi_alt").format(t=t))}"></video><figcaption>{t}</figcaption></figure>'
        for s, t in list(zip(CGI_LOOPS, names))[:n])


# ------------------------------------------------------------------ pages
def home():
    feat = ['y8e8dVpC8Y8', 'HUCT3fpMwro', 'CaEpDxcQTCc', 'JT1DtpHhIiQ', 'SLy5pIf6GoM', '1r3RrJj6mlE']
    works = ''.join(work_card(VID[i]) for i in feat)
    clients = []
    for v in R.VIDEOS:
        n = ref(v['client']).split(' · ')[0]
        tr_n = v['client'][1] if isinstance(v['client'], tuple) else v['client']
        if n not in clients and v['kind'] != 'cgi' and 'projesi' not in tr_n and n != 'Mozaik Film':
            clients.append(n)
    for n in ['Erik Otomotiv · Nissan', 'Maharet Restaurant', 'Mutfacto', 'Zarifzade Baklava']:
        if n not in clients:
            clients.append(n)
    cl = ''.join(f'<li>{esc(n)}</li>' for n in clients)
    facts = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in T('facts'))
    cred = ''
    if 'cred' in UI[L]:
        items = ''.join(f'<li style="--sc:{c}"><b>{a}</b><span>{b}</span></li>'
                        for c, (a, b) in zip([C['yellow'], C['teal'], C['pink']], T('cred')))
        cred = f'''<section class="cred-sec" style="--c:{C['yellow']};padding-top:0">
  <div class="wrap">
    <div class="sec-head"><h2>{T('cred_h')}</h2></div>
    <ul class="cred">{items}</ul>
  </div>
</section>
'''
    body = f'''<section class="mz-hero" aria-label="Mozaik Film">
  <picture>
    <source media="(max-width:700px)" srcset="/assets/img/mozaik-hero-m.jpg">
    <img src="/assets/img/mozaik-hero.jpg" width="2873" height="884" alt="{esc(T('hero_alt'))}" fetchpriority="high">
  </picture>
  <button class="mz-lens" type="button" hidden><i></i><span></span></button>
</section>
<section class="hero">
  <div class="wrap">
    <h1>{T('hero_h')}</h1>
    <div>
      <p class="lead">{T('hero_p')}</p>
      <div class="btns">
        <a class="btn solid" href="{url('isler')}">{T('btn_work')}</a>
        <a class="btn" href="{wa()}" target="_blank" rel="noopener">{WA_ICON} {T('wa_btn')}</a>
      </div>
      <dl class="facts">{facts}</dl>
    </div>
  </div>
</section>
{cred}
<section style="--c:{C['pink']};padding-top:0">
  <div class="wrap">
    <div class="sec-head"><h2>{T('what_h')}</h2><p>{T('what_p')}</p></div>
    {services_list()}
  </div>
</section>

<section style="--c:{C['orange']};padding-top:0">
  <div class="wrap">
    <div class="sec-head"><h2>{T('sel_h')}</h2><p>{T('sel_p')}</p></div>
    <div class="works">{works}</div>
    <p class="more"><a href="{url('isler')}">{T('all_work').format(n=len(R.VIDEOS))}</a></p>
  </div>
</section>

<section style="--c:{C['magenta']};padding-top:0">
  <div class="wrap split">
    <div class="sec-head" style="display:block;margin:0">
      <h2>{T('cgi_h')}</h2>
      <p style="margin-top:20px">{T('cgi_p')}</p>
      <p class="more"><a href="{url('3d')}">{T('cgi_more')}</a></p>
    </div>
    <div class="loops">{loop_figs(3)}</div>
  </div>
</section>

<section class="alt" style="--c:{C['green']}">
  <div class="wrap">
    <div class="sec-head"><h2>{T('how_h')}</h2><p>{T('how_p')}</p></div>
    {steps()}
  </div>
</section>

<section class="alt" style="--c:{C['blue']};padding-top:0">
  <div class="wrap">
    <div class="sec-head"><h2>{T('cl_h')}</h2><p>{T('cl_p')}</p></div>
    <ul class="clients">{cl}</ul>
  </div>
</section>

{instagram()}
{cta()}'''
    return shell('home', T('home_title'), T('home_desc'), body, '')


def hizmetler():
    out = ''
    svcs = services()
    for gk, _, _ in GROUPS_TR:
        gt, gd = T('groups')[gk]
        arts = ''
        for x in svcs:
            if x['group'] != gk:
                continue
            lis = ''.join(f'<li>{i}</li>' for i in x['items'])
            arts += f'''<article id="{x['slug']}" style="--sc:{x['c']}">
  <div><h3><a href="{url(x['slug'])}">{x['title']}</a></h3><p class="lead" style="margin-top:18px;font-size:18px">{x['text']}</p><p class="for">{T('for_who')}: {x['who']}</p>
  <p class="more" style="margin-top:20px"><a href="{url(x['slug'])}" style="--c:{x['c']}">{T('go_page').format(t=x['title'])}</a></p></div>
  <ul>{lis}</ul>
</article>'''
        out += f'''<section class="group" style="padding-bottom:40px">
  <div class="wrap">
    <div class="sec-head"><h2>{gt}</h2><p>{gd}</p></div>
    <div class="svc-full">{arts}</div>
  </div>
</section>'''
    body = page_hero(T('svc_hero_h'), T('svc_hero_p')) \
        + out + f'''<section class="alt" style="--c:{C['green']}"><div class="wrap"><div class="sec-head"><h2>{T('how_h')}</h2><p>{T('how_p2')}</p></div>{steps()}</div></section>''' \
        + cta(T('svc_cta_h'), T('svc_cta_p'))
    return shell('hizmetler', T('svc_title'), T('svc_desc'), body, 'hizmetler')


def isler():
    order = [v for v in R.VIDEOS if v.get('feat')] + [v for v in R.VIDEOS if not v.get('feat')]
    cards = ''.join(work_card(v) for v in order)
    present = []
    for v in R.VIDEOS:
        if v['kind'] not in present:
            present.append(v['kind'])
    if 'drone' not in present:
        present.append('drone')
    flt = f'<button type="button" data-k="all" aria-pressed="true">{T("all")}</button>' + ''.join(
        f'<button type="button" data-k="{k}" aria-pressed="false"><i style="--kc:{KIND_C[k]}"></i>{kind_name(k)}</button>'
        for k in present)
    body = page_hero(T('work_h'), T('work_p')) + f'''
<section style="padding-top:0">
  <div class="wrap">
    <div class="filters" role="group" aria-label="{T('filter')}">{flt}</div>
    <p class="count" aria-live="polite">{T('count').format(n=len(order))}</p>
    <div class="works">{cards}</div>
    <p class="more"><a href="{YT}" target="_blank" rel="noopener">{T('yt_more')}</a></p>
  </div>
</section>
{instagram()}
{cta()}'''
    return shell('isler', T('work_title'), T('work_desc'), body, 'isler')


def service_page(slug):
    svcs = services()
    x = next(s for s in svcs if s['slug'] == slug)
    w = x.get('works', {})
    vids = [v for v in R.VIDEOS if v['kind'] in w.get('kind', []) or set(v.get('discs', [])) & set(w.get('disc', []))]
    vids = sorted(vids, key=lambda v: (not v.get('feat'), -R.YEAR.get(v['v'], 0)))[:9]
    lis = ''.join(f'<li>{i}</li>' for i in x['items'])
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in x['faq'])
    others = ''.join(f'<a href="{url(o["slug"])}" style="--sc:{o["c"]}"><i></i>{o["title"]}</a>' for o in svcs if o['slug'] != slug)
    loops = ''
    if x.get('loops'):
        loops = f'''<section style="padding-top:0"><div class="wrap"><div class="loops wide">{loop_figs()}</div>
<p class="small mute" style="margin-top:16px">{T('loops_note')}</p></div></section>'''
    works = ''
    if vids:
        cards = ''.join(work_card(v) for v in vids)
        works = f'''<section style="padding-top:0">
  <div class="wrap">
    <div class="sec-head"><h2>{T('area_h')}</h2><p>{T('area_p')}</p></div>
    <div class="works">{cards}</div>
    <p class="more"><a href="{url('isler')}">{T('see_all')}</a></p>
  </div>
</section>'''
    w_link = wa(T('wa_for').format(t=x['title']))
    body = f'''<section class="page-hero">
  <div class="wrap">
    <p class="crumb"><a href="{url('hizmetler')}">{T('crumb')}</a></p>
    <h1>{x['title']}</h1>
    <p class="lead">{x['text']}</p>
    <div class="btns"><a class="btn solid" href="{w_link}" target="_blank" rel="noopener">{WA_ICON} {T('quote_btn')}</a><a class="btn" href="tel:{TEL}" dir="ltr">{phone()}</a></div>
  </div>
</section>
{loops}
<section style="padding-top:0">
  <div class="wrap split" style="align-items:start">
    <div class="sec-head" style="display:block;margin:0"><h2>{T('incl_h')}</h2><p style="margin-top:20px">{x['detail']}</p><p class="for" style="margin-top:18px">{T('for_who')}: {x['who']}</p></div>
    <div class="svc-full"><article style="--sc:{x['c']};grid-template-columns:1fr;padding:0;border:0"><ul>{lis}</ul></article></div>
  </div>
</section>
{works}
<section class="alt" style="--c:{C['green']}"><div class="wrap"><div class="sec-head"><h2>{T('how_h')}</h2><p>{T('how_p3')}</p></div>{steps()}</div></section>
<section>
  <div class="wrap split" style="align-items:start">
    <div class="sec-head" style="display:block;margin:0"><h2>{T('faq_h')}</h2></div>
    <div class="faq">{faq}</div>
  </div>
</section>
<section style="padding-top:0">
  <div class="wrap">
    <div class="sec-head"><h2>{T('others_h')}</h2><p>{T('others_p')}</p></div>
    <div class="chips">{others}</div>
  </div>
</section>
{cta(T('svc_cta').format(t=x['title']), T('svc_cta2'), w_link)}'''
    place = 'Mozaik Film, Şanlıurfa ve İstanbul.' if L == 'tr' else ('Mozaik Film, Turkey.' if L == 'en' else 'موزاييك فيلم، تركيا.')
    return shell(slug, f"{x['title']} | {'Mozaik Film' if L != 'ar' else 'موزاييك فيلم'}", f"{x['text']} {place}", body, slug)


def hakkimizda():
    tli = ''.join(f'<li style="--sc:{c}"><b>{y}</b><p>{t}</p></li>' for c, (y, t) in zip(TL_C, T('tl')))
    tri = ''.join(f'<div style="--sc:{c}"><h3>{h}</h3><p>{p}</p></div>' for c, (h, p) in zip(TRIO_C, T('trio')))
    body = page_hero(T('about_h'), T('about_p')) + f'''
<section style="padding-top:0">
  <div class="wrap split" style="align-items:start">
    <div class="sec-head" style="display:block;margin:0"><h2>{T('story_h')}</h2><p style="margin-top:20px">{T('story_p')}</p></div>
    <ol class="timeline">{tli}</ol>
  </div>
</section>
<section style="padding-top:0">
  <div class="wrap">
    <div class="sec-head"><h2>{T('trio_h')}</h2><p>{T('trio_p')}</p></div>
    <div class="trio">{tri}</div>
  </div>
</section>
<section style="padding-top:0">
  <div class="wrap split">
    <div class="sec-head" style="display:block;margin:0"><h2>{T('founder_h')}</h2></div>
    <div><p class="lead">{T('founder_p')}</p>
    <p class="more"><a href="https://bilalrahat.com.tr" target="_blank" rel="noopener">bilalrahat.com.tr</a></p></div>
  </div>
</section>
{cta()}'''
    return shell('hakkimizda', T('about_title'), T('about_desc'), body, 'hakkimizda')


def iletisim():
    body = page_hero(T('contact_h'), T('contact_p')) + f'''
<section style="padding-top:0">
  <div class="wrap">
    <div class="btns" style="margin:0 0 40px">
      <a class="btn solid" href="{wa()}" target="_blank" rel="noopener">{WA_ICON} {T('wa_btn')}</a>
      <a class="btn" href="tel:{TEL}">{T('call')}: <span dir="ltr">{phone()}</span></a>
    </div>
    <div class="contact">
      <div style="--sc:{C['purple']}"><h3>{T('email')}</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p><p><a href="mailto:{EMAIL2}">{EMAIL2}</a></p><p class="mute small">{T('email_note')}</p></div>
      <div style="--sc:{C['pink']}"><h3>{T('social')}</h3><p><a href="{IG}" target="_blank" rel="noopener">Instagram: @mozaikfilm</a></p><p><a href="{YT}" target="_blank" rel="noopener">YouTube: @mozaikfilm</a></p></div>
      <div style="--sc:{C['orange']}"><h3>{T('urfa_off')}</h3><p>{T('addr_urfa')}</p><p><a href="{MAP_URFA}" target="_blank" rel="noopener">{T('map')}</a></p></div>
      <div style="--sc:{C['blue']}"><h3>{T('ist_off')}</h3><p>{T('addr_ist')}</p><p><a href="{MAP_IST}" target="_blank" rel="noopener">{T('map')}</a></p></div>
    </div>
  </div>
</section>
{instagram()}'''
    return shell('iletisim', T('contact_title'), T('contact_desc'), body, 'iletisim')


def notfound():
    body = page_hero(T('nf_h'), T('nf_p')) + \
        f'<section style="padding-top:0"><div class="wrap"><div class="btns" style="margin:0"><a class="btn solid" href="{url("")}">{T("nf_home")}</a><a class="btn" href="{url("isler")}">{T("nf_work")}</a></div></div></section>'
    return shell('404', T('nf_title'), T('nf_p'), body, None)


PAGES = {'': home, 'hizmetler': hizmetler, 'isler': isler, 'hakkimizda': hakkimizda, 'iletisim': iletisim}
for _x in SERVICES_TR:
    PAGES[_x['slug']] = (lambda sl: (lambda: service_page(sl)))(_x['slug'])

urls = ''
for L in LANGS:
    for key, fn in PAGES.items():
        d = url(key).strip('/') or '.'
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(fn())
        alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{lg}" href="{BASE}{url(key, lg)}"/>' for lg in LANGS)
        urls += f'<url><loc>{BASE}{url(key)}</loc>{alts}</url>'
L = 'tr'
open('404.html', 'w', encoding='utf-8').write(notfound())

open('sitemap.xml', 'w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">{urls}</urlset>\n')
open('robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n')
open('CNAME', 'w').write('mozaikfilm.com.tr\n')
open('.nojekyll', 'w').write('')
print('ok')
