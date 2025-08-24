# app/services/superlig_scraper.py
import re
import time
import json
from pathlib import Path
import requests
from bs4 import BeautifulSoup

MACKOLIK_FIXTURE_URL = "https://www.mackolik.com/puan-durumu/t%C3%BCrkiye-s%C3%BCper-lig/fikstur/482ofyysbdbeoxauk19yg7tdt"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119 Safari/537.36"

CACHE_DIR = Path("instance")  # Flask default writable area
CACHE_FILE = CACHE_DIR / "superlig_fixtures.json"
CACHE_TTL = 60 * 30  # 30 dk cache

def _parse_fixture(html: str):
    """
    Mackolik yeni fikstür sayfası statik HTML veriyor.
    DOM stabil isimler yayınlamadığından, esnek bir çözüm:
    - 'MS', 'ERT' veya 'HH:MM' durum linklerini 'maç başı' kabul ediyoruz
    - Sonra aynı bloktaki takım adlarını ve skorları topluyoruz
    - Üstteki tarih başlıklarını en yakın öncül başlık olarak eşliyoruz
    """
    soup = BeautifulSoup(html, "lxml")

    # Tarih başlıklarını sırayla topla (ör: "Cuma 08.08.2025")
    date_headings = []
    for el in soup.find_all(text=re.compile(r"(Pazartesi|Salı|Çarşamba|Perşembe|Cuma|Cumartesi|Pazar)\s+\d{2}\.\d{2}\.\d{4}")):
        date_headings.append(el.strip())

    # Bir öğe maç başlangıcı mı?
    def is_status_text(txt):
        if not txt:
            return False
        txt = txt.strip()
        return txt in ("MS", "ERT") or re.match(r"^\d{1,2}:\d{2}$", txt)

    matches = []
    current_date = None

    # HTML akışında gez: tarih başlığı görünce current_date güncel kalsın
    # Maç bloklarını status anchor’larından yürüterek çıkar.
    for node in soup.descendants:
        # Tarih başlığı metni yakala
        if isinstance(node, str):
            s = node.strip()
            if s in date_headings:
                current_date = s
            continue

        # Maç başlangıcı olabilecek 'a' etiketi
        if getattr(node, "name", None) == "a" and is_status_text(node.get_text(strip=True)):
            status = node.get_text(strip=True)

            # Aynı blokta, takip eden kardeşlerde iki takım adı ve skor parçaları ara
            home, away, score = None, None, None
            digits = []  # skor için "0", "-", "3" vs.
            teams = []

            # Kardeşleri ve kuzenleri genişçe tara; 15-20 eleman içinde biter
            steps = 0
            cur = node
            while cur and steps < 30:
                cur = cur.next_sibling or getattr(cur, "contents", [None])[0]
                steps += 1
                if not cur:
                    break

                txt = None
                if isinstance(cur, str):
                    txt = cur.strip()
                else:
                    txt = cur.get_text(strip=True) if hasattr(cur, "get_text") else None

                if not txt:
                    continue

                # Skor parçaları
                if txt in ("-", "–") or re.match(r"^\d+$", txt):
                    digits.append(txt)
                    continue

                # Takım adı gibi görünen metinler (çok kısa/tek karakterleri ele)
                if len(txt) >= 2 and txt not in ("MS", "ERT") and not re.match(r"^\d{1,2}:\d{2}$", txt):
                    # Takım adlarını çoğunlukla <a> içinde görüyoruz; filtrele
                    # Çok uzun bölüm başlıkları vs. kaçsın diye sınırlı ekle
                    if len(teams) < 2:
                        teams.append(txt)

                # İki takımı bulduk ve skor parçaları da toplandıysa çık
                if len(teams) == 2 and (len(digits) >= 1):
                    break

            if len(teams) == 2:
                home, away = teams[0], teams[1]
                # Skoru birleştir
                # Örn: ['0','-','3'] -> "0-3" ; hiç skor yoksa saat olabilir
                if len(digits) >= 3:
                    score = f"{digits[0]}-{digits[-1]}"
                else:
                    # canlı/ertelenmiş/saat: statüyü göster, skor "-"
                    score = "-"

                matches.append({
                    "homeTeam": home,
                    "awayTeam": away,
                    "competition": "Süper Lig",
                    "utcDate": current_date or "",
                    "status": status,   # MS/ERT/HH:MM
                    "score": score
                })

    # Aynı maçın tekrarları, boş/parazit girişleri ayıkla
    cleaned = []
    seen = set()
    for m in matches:
        key = (m["utcDate"], m["homeTeam"], m["awayTeam"], m["score"], m["status"])
        if key in seen:
            continue
        seen.add(key)
        cleaned.append(m)

    return cleaned

def _download_html():
    r = requests.get(MACKOLIK_FIXTURE_URL, headers={"User-Agent": UA}, timeout=20)
    r.raise_for_status()
    return r.text

def get_superlig_matches(force=False):
    CACHE_DIR.mkdir(parents=True, exist_ok=True)

    if CACHE_FILE.exists() and not force:
        age = time.time() - CACHE_FILE.stat().st_mtime
        if age < CACHE_TTL:
            with open(CACHE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)

    html = _download_html()
    matches = _parse_fixture(html)

    # Boş geldiyse, tekrar dene (bazı anlarda sayfa boş dönebiliyor)
    if not matches:
        time.sleep(2)
        html = _download_html()
        matches = _parse_fixture(html)

    with open(CACHE_FILE, "w", encoding="utf-8") as f:
        json.dump(matches, f, ensure_ascii=False, indent=2)

    return matches
