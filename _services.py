# Mozaik Film hizmetleri. Her hizmetin kendi sayfası var: /<slug>/
# group: plan (planlama), prod (üretim), dig (yayın)
# works: hangi işler o sayfada gösterilir — kind (tür) ve/veya disc (bilalrahat.com.tr disiplinleri)

C = dict(purple='#6A33A6', yellow='#E8C21A', magenta='#9030B0', teal='#40C0C0', green='#40A060',
         orange='#F07020', blue='#3090C0', pink='#E05080', lime='#90D030', red='#D9457A')

FIYAT = ('Fiyat nasıl belirleniyor?',
         'Sabit bir fiyat listemiz yok. İhtiyacınızı dinleyip kapsamı, teslim sayısını ve süreyi yazan bir teklif hazırlıyoruz; '
         'onayınızdan sonra işe başlıyoruz.')

SERVICES = [
    dict(slug='sosyal-medya', group='plan', c=C['purple'], short='Sosyal medya',
         title='Sosyal medya yönetimi',
         text='Aylık içerik planı, paylaşım takvimi ve düzenli raporla sayfanız her ay plansız değil, hedefli çalışır.',
         detail='Her ayın başında içerik takvimini birlikte onaylıyoruz: hangi gün ne paylaşılacak, hangi kampanya öne çıkacak. '
                'Çekimleri ekibimiz yapar; tasarımları ve Reels kurgularını stüdyoda hazırlar, paylaşımları zamanında yayınlar. '
                'Ay sonunda erişim, etkileşim ve gelen mesaj sayılarını bir raporla önünüze koyarız.',
         items=['İçerik stratejisi ve aylık takvim', 'Post, story ve carousel tasarımı', 'Reels çekimi ve kurgusu',
                'Hesap yönetimi ve mesaj takibi', 'Rakip ve sektör analizi', 'Aylık performans raporu'],
         who='Restoranlar, oteller, okullar, otomotiv bayileri, klinikler ve yerel markalar',
         works=dict(kind=['social']),
         faq=[('Paylaşımları kim yapıyor?', 'Aylık planı birlikte onaylıyoruz; tasarım, paylaşım ve hesap takibini ekibimiz yürütüyor. Siz yalnızca onay veriyorsunuz.'),
              ('Çekimler pakete dahil mi?', 'Pakete göre değişir. Aylık çekim günü, Reels ve gönderi sayısı teklifte yazılı olarak belirtilir.'),
              FIYAT]),
    dict(slug='marka-kimligi', group='plan', c=C['red'], short='Marka kimliği',
         title='Marka kimliği ve tasarım',
         text='Logodan sosyal medya şablonlarına kadar markanızın her yerde aynı görünmesini sağlayan kurumsal kimlik.',
         detail='Logonuz, renkleriniz ve yazı tipleriniz tek bir rehberde toplanır; böylece tabeladan Instagram kapaklarına kadar her şey '
                'aynı markadan çıkmış gibi görünür. Yeni açılan işletmeler için sıfırdan, mevcut markalar için yenileme olarak çalışıyoruz.',
         items=['Logo tasarımı ve yenileme', 'Renk ve tipografi rehberi', 'Sosyal medya şablonları ve kapak düzeni',
                'Katalog, menü ve sunum tasarımı', 'Logo animasyonu', 'Teklif ve kurumsal evrak tasarımı'],
         who='Yeni açılan işletmeler ve görünümünü yenilemek isteyen markalar',
         works=dict(disc=['digital']),
         faq=[('Mevcut logomu yenileyebilir misiniz?', 'Evet. Tanınırlığınızı kaybetmemek için mevcut logonuzu koruyarak sadeleştirebilir ya da baştan yeni bir kimlik hazırlayabiliriz.'),
              ('Hangi dosyaları teslim alıyorum?', 'Logonun baskı ve dijital kullanım için tüm formatlarını, renk kodlarını ve kullanım rehberini teslim ediyoruz.'),
              FIYAT]),
    dict(slug='dijital-reklam', group='plan', c=C['green'], short='Dijital reklam',
         title='Meta ve Google reklamları',
         text="Instagram, Facebook ve Google'da doğru kişiye ölçülebilir bir bütçeyle ulaşan reklam kurulumu ve yönetimi.",
         detail='Reklam bütçenizi Instagram, Facebook ve Google arasında hedefe göre dağıtıyoruz: mesaj, arama, form, satış ya da mağaza ziyareti. '
                'Reklam görselini ve videosunu kendimiz ürettiğimiz için kampanyayı kurmakla kalmıyor, içeriği de sonuca göre değiştirebiliyoruz.',
         items=['Kampanya kurulumu ve hedef kitle', 'Reklam görseli ve videosu', 'Piksel ve dönüşüm takibi',
                'Google Arama ve Haritalar reklamları', 'Haftalık optimizasyon', 'Bütçe ve sonuç raporu'],
         who='Satışını, randevusunu ya da mağaza ziyaretini artırmak isteyen işletmeler',
         works=dict(disc=['digital']),
         faq=[('Reklam bütçesi fiyata dahil mi?', "Hayır. Reklam bütçesi doğrudan sizin hesabınızdan Meta'ya ve Google'a ödenir; bizim ücretimiz kurulum, içerik ve yönetim içindir."),
              ('Sonuçları nasıl görüyorum?', 'Harcanan bütçe, ulaşılan kişi, gelen mesaj ve dönüşüm sayıları düzenli raporla size iletilir.'),
              FIYAT]),
    dict(slug='reels', group='prod', c=C['pink'], short='Reels',
         title='Reels ve kısa video',
         text='Telefon ekranı için kurgulanmış, ilk saniyede durduran dikey videolar. Çekimden seslendirmeye kadar.',
         detail="Bir Reels'in ilk iki saniyesi izlenip izlenmeyeceğini belirler. Senaryoyu bu ilk saniyelere göre yazıyor, çekimi dikey kadraja göre "
                'yapıyor, kurguyu altyazı, ses efekti ve müzikle tamamlıyoruz. Restoranlar, otomotiv bayileri, okullar ve klinikler için düzenli seriler üretiyoruz.',
         items=['Reels, TikTok ve Shorts kurgusu', 'Sunuculu ve röportajlı çekimler', 'Senaryo ve kanca yazımı',
                'Motion grafik ve altyazı', 'Seslendirme ve müzik', 'Aylık video serileri'],
         who='Her hafta düzenli video paylaşmak isteyen markalar',
         works=dict(kind=['social']),
         faq=[('Videoda kim konuşuyor?', 'İsterseniz kendi ekibinizden biri, isterseniz bizim sunucumuz. Seslendirmeli videolarda kamera karşısına geçmek gerekmez.'),
              ('Ayda kaç video çekiliyor?', 'Paketinize göre. Genelde tek çekim gününde birkaç haftalık video birden çekilir.'),
              FIYAT]),
    dict(slug='reklam-filmi', group='prod', c=C['orange'], short='Reklam filmi',
         title='Reklam ve tanıtım filmi',
         text='Senaryodan renk düzenine kadar kurumsal tanıtım ve reklam filmleri. İhracat yapan firmalar için Türkçe, İngilizce, Arapça ve Fransızca versiyonlar.',
         detail="2009'dan beri fabrikalar, inşaat firmaları, okullar, belediyeler ve markalar için tanıtım ve reklam filmi çekiyoruz. "
                'Senaryo, çekim planı, ışık, drone, kurgu, renk düzeni, seslendirme ve müzik tek ekipte yürür.',
         items=['Senaryo ve storyboard', 'Kurumsal tanıtım filmi', 'Reklam filmi', 'Belgesel ve okul filmleri',
                'Kurgu, renk düzeni ve ses', 'Çok dilli seslendirme ve altyazı'],
         who='Fabrikalar, inşaat firmaları, okullar, kamu kurumları ve markalar',
         works=dict(kind=['corp', 'ad', 'doc', 'school', 'public']),
         faq=[('Senaryoyu kim yazıyor?', 'Biz yazıyoruz. Firmanızı ve hedefinizi dinledikten sonra senaryoyu onayınıza sunuyor, onaydan sonra çekim planına geçiyoruz.'),
              ('Filmi başka dillerde alabilir miyim?', 'Evet. Türkçe, İngilizce, Arapça ve Fransızca seslendirme ya da altyazılı versiyonlar hazırlıyoruz.'),
              FIYAT]),
    dict(slug='drone', group='prod', c=C['teal'], short='Drone ve FPV',
         title='Drone ve FPV çekim',
         text='Tesisinizi, mekânınızı ya da şantiyenizi havadan veya tek planda içeriden gezen FPV filmler.',
         detail='Havadan çekim bir tesisi, bir oteli ya da şantiyeyi tek bakışta anlatır. FPV drone ise kapıdan girip mekânın içinde kesintisiz tek '
                "planda dolaşır. Uluyıl İnşaat'ın Türkiye genelindeki projelerinden Şanlıurfa'daki restoranlara kadar pek çok projede uçtuk.",
         items=['FPV tek plan filmler', 'Havadan tanıtım çekimi', 'İnşaat süreç filmleri', 'Otel, restoran ve fabrika içi uçuşlar',
                'Etkinlik ve festival çekimi', 'Havadan fotoğraf'],
         who='Oteller, restoranlar, fabrikalar ve inşaat projeleri',
         works=dict(kind=['drone', 'build'], disc=['drone']),
         faq=[('FPV tek plan nedir?', 'Küçük ve çevik bir drone ile mekânın dışından içine, kesintisiz tek bir planda gezilen çekimdir. Kurgu kesmesi olmadan mekânı baştan sona gösterir.'),
              ('Her yerde uçabiliyor musunuz?', 'Uçuş kısıtlaması olan bölgelerde çekimi gerekli izin süreçlerine göre planlıyoruz.'),
              FIYAT]),
    dict(slug='fotograf', group='prod', c=C['yellow'], short='Fotoğraf',
         title='Ürün ve mekân fotoğrafı',
         text='Menü, katalog, e-ticaret ve sosyal medya için stüdyoda ya da yerinde çekilen fotoğraflar.',
         detail='Ürünü stüdyoda temiz ışıkta, yemeği sıcakken, mekânı en iyi saatinde çekiyoruz. Fotoğraflar sosyal medya, menü, '
                'web sitesi ve baskı için ayrı ayrı hazırlanıp teslim edilir.',
         items=['Stüdyo ürün fotoğrafı', 'Yemek ve menü fotoğrafı', 'Mekân ve otel fotoğrafı', 'E-ticaret için beyaz fon',
                'Kurumsal portre ve ekip', 'Rötuş ve renk düzeni'],
         who='Restoranlar, e-ticaret markaları, oteller ve üreticiler',
         works=dict(disc=['photo']),
         faq=[('Ürünleri stüdyoya mı getirmeliyim?', 'Küçük ürünler stüdyoda çekilir; yemek, mekân ve büyük ürünler için ekibimiz yerinize gelir.'),
              ('Fotoğraflar ne zaman teslim edilir?', 'Seçim ve rötuştan sonra, çekimin büyüklüğüne göre teklifte yazan sürede teslim edilir.'),
              FIYAT]),
    dict(slug='3d', group='prod', c=C['magenta'], short='3D modelleme',
         title='3D modelleme ve CGI',
         text='Ürününüzü 3D modelleyip stüdyo kalitesinde render ve animasyona dönüştürüyoruz. Ürün daha üretilmeden reklamı hazır olur.',
         detail='Ürününüzü bilgisayarda birebir modelleyip ışığını, malzemesini ve hareketini biz kuruyoruz. Sonuç: çekimi mümkün olmayan açılar, '
                'kusursuz yüzeyler ve her mecraya uyan videolar. Çekim günü, numune ve stüdyo kirası gerekmez.',
         items=['Ürün modelleme ve render', '3D ürün ve lansman filmi', 'Patlatılmış görünüm ve teknik anlatım',
                '3D logo animasyonu', 'Reels için CGI içerik', 'E-ticaret için 360° ürün görselleri'],
         who='Üreticiler, kozmetik, ambalaj ve teknoloji markaları',
         works=dict(kind=['cgi'], disc=['cgi']), loops=True,
         faq=[('Ürün henüz üretilmediyse?', 'Teknik çizimden, ölçülerden ya da numune fotoğraflarından modelleyebiliyoruz; ürün piyasaya çıkmadan reklamı hazır olur.'),
              ('Hangi formatlarda teslim ediyorsunuz?', 'Sosyal medya için dikey ve kare video, web için yatay video ve yüksek çözünürlüklü görseller.'),
              FIYAT]),
    dict(slug='web-sitesi', group='dig', c=C['blue'], short='Web ve QR',
         title='Web sitesi ve QR çözümleri',
         text='Hızlı açılan, mobil uyumlu web siteleri; restoran ve kafeler için QR menü ve QR satış sayfaları.',
         detail="Müşteriler sizi Google'da aradığında karşılarına çıkan ilk yer web sitenizdir. Hızlı açılan, telefonda düzgün görünen, "
                'WhatsApp\'a ve haritaya tek dokunuşla bağlanan siteler kuruyoruz. Alan adını ve kurumsal e-postanızı da biz ayarlıyoruz.',
         items=['Kurumsal web sitesi', 'QR menü', 'QR satış sayfası', 'Alan adı ve kurumsal e-posta',
                'Google Haritalar ve arama görünürlüğü', 'WhatsApp sipariş kurgusu'],
         who='Web sitesi olmayan ya da sitesi eskimiş işletmeler, restoran ve kafeler',
         works=dict(), faq=[
             ('Alan adı ve e-posta da dahil mi?', 'Alan adını alıyor, kurumsal e-postanızı kuruyor ve siteyi yayına alıyoruz. Bu siteyi de aynı şekilde kurduk.'),
             ('Sonradan değişiklik yapılabilir mi?', 'Evet. Menü, fiyat ve içerik değişikliklerini sizin için biz yapıyoruz.'),
             FIYAT]),
]

GROUPS = [
    ('plan', 'Planlıyoruz', 'Ne paylaşılacağına, markanın nasıl görüneceğine ve reklam bütçesinin nereye gideceğine birlikte karar veriyoruz.'),
    ('prod', 'Üretiyoruz', 'Video, fotoğraf, drone ve 3D: içeriğin tamamı kendi ekibimizle, kendi ekipmanımızla çekilir ve kurgulanır.'),
    ('dig', 'Yayınlıyoruz', 'Ürettiğimiz içeriğin buluşacağı web sitesi, QR menü ve satış sayfalarını da biz kuruyoruz.'),
]
