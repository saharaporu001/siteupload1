
SahaRaporcusu Site Düzeltmeleri
===============================

1) Anasayfa 'Eleştiriler' görünmüyordu:
   - app/routes/main.py > index(): Artık son 6 eleştiriyi ve 8 transferi çekip index.html'e gönderiyor.
   - app/templates/index.html: 'Son Eleştiriler' ve 'Transfer Dedikoduları' bölümleri eklendi.

2) Transfer görselleri gözükmüyordu:
   - app/templates/transfers.html ve index.html için resim yolu mantığı güçlendirildi.
     * Eğer veritabanında 'http...' veya '/static/...' ile kaydedilmişse doğrudan kullanılır.
     * Sadece dosya adı kaydedilmişse otomatik olarak 'static/uploads/<dosya>' üzerinden gösterilir.
   - app/static/uploads/ klasörü oluşturuldu (yoksa).

3) Sayfalandırma (pagination) URL'leri bozuktu:
   - critiques.html ve transfers.html şablonlarında kopuk/bozuk 'url_for' ifadeleri
     'url_for(request.endpoint, page=...)' şeklinde düzeltildi.

Not:
- Admin panelinde yükleme sırasında veritabanına image_url alanına sadece dosya adını
  kaydetmeniz önerilir (örn: 'messi.jpg'). Şablonlar bunu otomatik olarak '/static/uploads/' ile çözer.
- Alternatif olarak '/static/uploads/messi.jpg' veya tam URL de kaydedebilirsiniz; şablonlar her iki durumu da destekler.
