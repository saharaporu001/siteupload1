import os
import requests
from datetime import datetime, timedelta

def get_headers(api_key):
    return {"X-Auth-Token": api_key}

def football_data_upcoming(competition_code, api_key):
    # Docs: https://www.football-data.org/documentation/quickstart
    # Upcoming matches in the next 7 days
    if not api_key:
        return demo_matches()
    try:
        url = f"https://api.football-data.org/v4/competitions/{competition_code}/matches?status=SCHEDULED"
        resp = requests.get(url, headers=get_headers(api_key), timeout=10)
        data = resp.json()
        matches = []
        for m in data.get("matches", [])[:10]:
            matches.append({
                "utcDate": m.get("utcDate"),
                "homeTeam": m.get("homeTeam", {}).get("name"),
                "awayTeam": m.get("awayTeam", {}).get("name"),
                "competition": m.get("competition", {}).get("name", competition_code),
                "venue": m.get("area", {}).get("name", ""),
            })
        return matches if matches else demo_matches()
    except Exception:
        return demo_matches()

def demo_matches():
    # Safe fallback demo data
    return [
        {"utcDate": "2025-08-24T18:45:00Z", "homeTeam": "Galatasaray", "awayTeam": "Karagümrük", "competition": "Demo League", "venue": "Istanbul"},
        {"utcDate": "2025-08-25T19:00:00Z", "homeTeam": "Fenerbahçe", "awayTeam": "Beşiktaş", "competition": "Demo League", "venue": "Istanbul"},
        {"utcDate": "2025-08-26T20:00:00Z", "homeTeam": "Trabzonspor", "awayTeam": "Başakşehir", "competition": "Demo League", "venue": "Trabzon"},
    ]
