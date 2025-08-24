# SahaRaporcusu — Eleştiri • Transfer • İstatistik (Flask)

Kurumsal ve şık bir futbol içerik sitesi. Ücretsiz çalışır, SQLite kullanır, API anahtarı yoksa demo istatistik verisi gösterir.

## Özellikler
- Anasayfa: manşet alanı + son eleştiriler (YouTube embed) + transfer kutusu + haftanın maçları
- Sayfalar: Eleştiriler, Transferler, İstatistikler, Hakkımızda
- Basit Yönetim Paneli: `/admin?token=ADMIN_TOKEN` ile içerik ekleme
- İstatistikler: Football-Data API (opsiyonel) — yoksa demo veri

## Kurulum (Yerel)
```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env  # Düzenle: SECRET, ADMIN_TOKEN, opsiyonel API
python app.py
# tarayıcı: http://127.0.0.1:5000
```

### İçerik Ekleme
- Yönetim: `http://127.0.0.1:5000/admin?token=YOUR_ADMIN_TOKEN`
- Eleştiri eklerken YouTube linkini normal ver: `https://www.youtube.com/watch?v=XXXX`

## Ücretsiz Yayınlama (Render)
1. Repo oluştur ve bu klasörü yükle.
2. Render.com > New Web Service > Python > Build: `pip install -r requirements.txt` > Start: `gunicorn app:app`
3. Environment Variables:
   - `FLASK_SECRET_KEY` (zorunlu)
   - `ADMIN_TOKEN` (zorunlu)
   - `DATABASE_URL` (isteğe bağlı, boş bırakılırsa SQLite dosyası)
   - `FOOTBALL_API_KEY` (opsiyonel)
   - `FOOTBALL_COMPETITION_CODE` (örn: PL, PD, SA)

## Notlar
- Bu proje iddia/bahis içermez. Sadece bilgilendirici istatistik ve yorum sunar.
- Logo `app/static/img/logo.png` konumunda.
