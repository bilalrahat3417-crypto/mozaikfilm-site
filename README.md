# mozaikfilm.com.tr

Mozaik Film web sitesi. GitHub Pages ile yayında (CNAME: mozaikfilm.com.tr, DNS METUnic).

- Sayfaları üret: `python3 gen.py` (Türkçe /, İngilizce /en/, Arapça /ar/ — tüm sayfalar ve hizmet sayfaları)
- İngilizce ve Arapça metinler: `_i18n.py` (arayüz metinleri `UI`, hizmet metinleri `SVC`). Türkçe metinler `gen.py` içindeki `UI_TR` ve `_services.py`.
- İşler listesi: `_refs.py` (bilalrahat.com.tr ile aynı arşiv). Kapak görselleri `assets/work/<youtube-id>.jpg`
- Instagram bölümü: `gen.py` içindeki `IG_POSTS` listesine son paylaşımların kodlarını yaz, yeniden üret, push et.
- Renkler: Mozaik teklif şablonu ve logo renkleri (`assets/site.css`). Sayfa geçişi: `assets/site.js` (mozaik karolar).
- Mail: info@ ve bilgi@mozaikfilm.com.tr (Zoho Mail ücretsiz plan).
