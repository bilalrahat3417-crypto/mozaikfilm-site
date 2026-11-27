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
    dict(slug='kurumsal-kimlik', group='plan', c=C['red'], short='Kurumsal kimlik',
         title='Kurumsal kimlik ve logo tasarımı',
         text='Logodan sosyal medya şablonlarına kadar markanızın her yerde aynı görünmesini sağlayan kurumsal kimlik.',
         detail='Logonuz, renkleriniz ve yazı tipleriniz tek bir rehberde toplanır; böylece tabeladan Instagram kapaklarına kadar her şey '
                'aynı markadan çıkmış gibi görünür. Yeni açılan işletmeler için sıfırdan, mevcut markalar için yenileme olarak çalışıyoruz.',
         items=['Logo tasarımı ve yenileme', 'Renk ve tipografi rehberi', 'Kartvizit, antetli kâğıt, zarf ve dosya',
                'Sosyal medya şablonları ve kapak düzeni', 'Katalog, broşür, menü ve sunum tasarımı', 'Tabela, araç giydirme ve logo animasyonu'],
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
    dict(slug='kurumsal-tanitim', group='prod', c=C['orange'], short='Kurumsal tanıtım',
         title='Kurumsal tanıtım filmi',
         text='Firmanızı, tesisinizi ve ekibinizi birkaç dakikada anlatan tanıtım filmi. İhracat yapan firmalar için Türkçe, İngilizce, Arapça ve Fransızca versiyonlar.',
         detail="2009'dan beri fabrikalar, inşaat firmaları, okullar ve kamu kurumları için tanıtım filmi çekiyoruz. "
                'Firmanızı dinleyip senaryoyu yazıyor, üretim hattını, tesisi ve ekibi yerden ve havadan çekiyor; kurgu, renk düzeni, '
                'seslendirme ve müzikle fuarda, web sitesinde ve sunumlarda kullanılacak hâle getiriyoruz.',
         items=['Senaryo ve çekim planı', 'Tesis, üretim ve ekip çekimi', 'Drone ve FPV ile havadan görüntü',
                'Yönetici ve çalışan röportajları', 'Kurgu, renk düzeni ve ses', 'Çok dilli seslendirme ve altyazı'],
         who='Fabrikalar, ihracatçılar, inşaat firmaları, okullar, hastaneler ve kamu kurumları',
         works=dict(kind=['corp', 'doc', 'school', 'public']),
         faq=[('Senaryoyu kim yazıyor?', 'Biz yazıyoruz. Firmanızı ve hedefinizi dinledikten sonra senaryoyu onayınıza sunuyor, onaydan sonra çekim planına geçiyoruz.'),
              ('Filmi başka dillerde alabilir miyim?', 'Evet. Türkçe, İngilizce, Arapça ve Fransızca seslendirme ya da altyazılı versiyonlar hazırlıyoruz.'),
              ('Film ne kadar sürüyor?', 'Genelde 2–4 dakikalık ana film ve sosyal medya için 30–60 saniyelik kısa versiyonlar hazırlıyoruz.'),
              FIYAT]),
    dict(slug='reklam-filmi', group='prod', c=C['purple'], short='Reklam filmi',
         title='Reklam filmi',
         text='Televizyon, sinema, YouTube ve sosyal medya için ürününüzü ya da kampanyanızı tek bir fikirle anlatan reklam filmleri.',
         detail='Bir reklam filmi tek bir fikri akılda bırakmalı. Fikri ve senaryoyu birlikte buluyor, oyuncu, mekân, ışık, kurgu, renk ve sesi '
                'tek ekipte yürütüyoruz. Aynı çekimden televizyon, YouTube ve dikey sosyal medya versiyonlarını da çıkarıyoruz.',
         items=['Fikir ve senaryo', 'Storyboard ve çekim planı', 'Oyuncu, mekân ve sanat yönetimi',
                'Kurgu, renk düzeni ve ses', 'TV, YouTube ve sosyal medya versiyonları', 'Kampanya lansman filmleri'],
         who='Kampanya, lansman ya da yeni ürün duyurusu yapacak markalar',
         works=dict(kind=['ad']),
         faq=[('Oyuncu bulabiliyor musunuz?', 'Evet. Senaryoya göre oyuncu, sunucu ve seslendirme sanatçısını biz ayarlıyoruz.'),
              ('Hangi formatlarda teslim ediyorsunuz?', 'Yatay (TV, YouTube), dikey (Reels, TikTok) ve kare versiyonlar; isteğe göre 15, 30 ve 60 saniyelik kesimler.'),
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
    dict(slug='promosyon-urunleri', group='prod', c=C['lime'], short='Promosyon ürünleri',
         title='Promosyon ürünleri ve baskı',
         text='Logonuzun basıldığı kalem, defter, ajanda, kupa, termos, çanta, tişört ve fuar malzemeleri. Tasarımdan teslimata kadar.',
         detail='Promosyon ürünü, markanızın müşterinin masasında ve elinde kalan parçasıdır. Ürünü bütçenize göre seçiyor, logonuzu ve '
                'kurumsal renklerinizi ürüne uygun şekilde yerleştiriyor, baskıyı ve paketlemeyi takip edip teslim ediyoruz. '
                'Kurumsal kimliğinizi de biz hazırladıysak her şey aynı markadan çıkmış gibi görünür.',
         items=['Kalem, defter, ajanda ve takvim', 'Kupa, termos ve matara', 'Bez çanta, karton çanta ve ambalaj',
                'Tişört, polo, şapka ve iş kıyafeti', 'Fuar standı, roll-up ve branda', 'Kurumsal hediye setleri'],
         who='Fuara katılan, bayram ve yılbaşında hediye gönderen, ekibini giydiren firmalar',
         works=dict(),
         faq=[('En az kaç adet sipariş verilebiliyor?', 'Ürüne ve baskı tekniğine göre değişir. Teklifte her ürün için en az adet ve teslim süresi yazılı olarak belirtilir.'),
              ('Tasarım da sizden mi?', 'Evet. Logonuzu ve renklerinizi ürüne uygun hâle getiriyor, baskıdan önce onayınıza sunuyoruz.'),
              FIYAT]),
    dict(slug='web-sitesi', group='dig', c=C['blue'], short='Web sitesi',
         title='Kurumsal web sitesi',
         text='Hızlı açılan, telefonda düzgün görünen, WhatsApp\'a ve haritaya tek dokunuşla bağlanan web siteleri. Alan adı ve kurumsal e-posta dahil.',
         detail="Müşteriler sizi Google'da aradığında karşılarına çıkan ilk yer web sitenizdir. Hızlı açılan, telefonda düzgün görünen, "
                'WhatsApp\'a ve haritaya tek dokunuşla bağlanan siteler kuruyoruz. Alan adını ve kurumsal e-postanızı da biz ayarlıyoruz.',
         items=['Kurumsal web sitesi', 'Hizmet ve ürün sayfaları', 'Alan adı ve kurumsal e-posta',
                'WhatsApp ve telefonla iletişim', 'Çok dilli site', 'Bakım ve içerik güncelleme'],
         who='Web sitesi olmayan ya da sitesi eskimiş işletmeler',
         works=dict(), faq=[
             ('Alan adı ve e-posta da dahil mi?', 'Alan adını alıyor, kurumsal e-postanızı kuruyor ve siteyi yayına alıyoruz. Bu siteyi de aynı şekilde kurduk.'),
             ('Sonradan değişiklik yapılabilir mi?', 'Evet. İçerik, fotoğraf ve fiyat değişikliklerini sizin için biz yapıyoruz.'),
             FIYAT]),
    dict(slug='google-seo', group='dig', c=C['green'], short='Google SEO',
         title='Google SEO ve Haritalar',
         text="Müşterileriniz sizi Google'da ve Haritalar'da aradığında üst sıralarda çıkmanız için site, içerik ve işletme profili çalışması.",
         detail="İnsanlar bir hizmeti önce Google'da arar: \"Şanlıurfa diş hekimi\", \"yakınımdaki restoran\". Web sitenizi arama motorlarının "
                'anlayacağı şekilde düzenliyor, işletme profilinizi fotoğraf, video ve doğru bilgilerle güncelliyor, yorum toplama düzenini kuruyoruz. '
                'Sonuçları anahtar kelime sıralaması ve gelen arama sayısıyla raporluyoruz.',
         items=['Anahtar kelime ve rakip analizi', 'Site içi SEO ve hız iyileştirme', 'Google İşletme Profili kurulumu ve yönetimi',
                'Haritalar fotoğraf, video ve gönderileri', 'Yorum toplama ve yanıtlama düzeni', 'Aylık sıralama raporu'],
         who="Google'da ve Haritalar'da bulunmak isteyen yerel işletmeler, klinikler, restoranlar ve oteller",
         works=dict(), faq=[
             ('Ne zaman sonuç alırım?', "Google İşletme Profili düzenlemeleri genelde birkaç hafta içinde etkisini gösterir; organik arama sıralaması ise birkaç ay süren düzenli bir çalışmadır."),
             ('SEO ile Google reklamı arasındaki fark ne?', 'Reklamda tıklama başına ödeme yaparsınız ve bütçe bitince görünürlük durur. SEO ise ücretsiz aramalarda kalıcı olarak üst sıralarda çıkmanızı sağlar.'),
             FIYAT]),
    dict(slug='qr-menu', group='dig', c=C['yellow'], short='QR menü',
         title='QR menü ve QR satış sayfası',
         text='Restoran, kafe ve oteller için fotoğraflı, çok dilli, fiyatı anında güncellenen QR menüler ve WhatsApp\'tan sipariş alan satış sayfaları.',
         detail='Masaya konan QR kodu okutulduğunda menünüz telefonda fotoğraflı ve kategorili açılır. Fiyat değiştiğinde yeni menü bastırmaya gerek kalmaz; '
                'değişikliği aynı gün yapıyoruz. Yemek fotoğraflarını da kendimiz çektiğimiz için menü, Instagram sayfanızla aynı kalitede görünür.',
         items=['Fotoğraflı ve kategorili QR menü', 'Türkçe, İngilizce ve Arapça menü', 'Masa ve tezgâh QR standları',
                'WhatsApp\'tan sipariş alan satış sayfası', 'Menü fotoğrafı çekimi', 'Fiyat ve ürün güncelleme'],
         who='Restoranlar, kafeler, oteller, pastaneler ve paket servis yapan işletmeler',
         works=dict(), faq=[
             ('Fiyatları kim güncelliyor?', 'Fiyat ve ürün değişikliklerini bize iletmeniz yeterli; menüyü aynı gün güncelliyoruz.'),
             ('Uygulama indirmek gerekiyor mu?', 'Hayır. QR kod telefonun kamerasıyla okutulur, menü doğrudan tarayıcıda açılır.'),
             FIYAT]),
]

GROUPS = [
    ('plan', 'Planlıyoruz', 'Ne paylaşılacağına, kurumsal kimliğinizin nasıl görüneceğine ve reklam bütçesinin nereye gideceğine birlikte karar veriyoruz.'),
    ('prod', 'Üretiyoruz', 'Tanıtım ve reklam filmi, video, fotoğraf, drone, 3D ve promosyon ürünleri: hepsi kendi ekibimizle üretilir.'),
    ('dig', 'Yayınlıyoruz', 'Web sitesi, Google SEO ve QR menü: müşterinin sizi bulduğu ve sipariş verdiği yerleri de biz kuruyoruz.'),
]

ORDER = ['sosyal-medya', 'kurumsal-kimlik', 'dijital-reklam',
         'kurumsal-tanitim', 'reklam-filmi', 'reels', 'drone', 'fotograf', '3d', 'promosyon-urunleri',
         'web-sitesi', 'google-seo', 'qr-menu']
SERVICES.sort(key=lambda x: ORDER.index(x['slug']))
