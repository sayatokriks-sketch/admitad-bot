import requests
import time
import random
from datetime import datetime

# === CONFIG ===
CLIENT_ID = "YOUR_CLIENT_ID"
CLIENT_SECRET = "YOUR_CLIENT_SECRET"
REDIRECT_URI = "https://example.com"
TOKEN_URL = "https://api.admitad.com/token/"
API_BASE = "https://api.admitad.com/"

# Твои офферы (из Admitad)
OFFERS = [
    {"name": "Finanzcheck.de", "url": "https://ad.admitad.com/g/yourlink1"},
    {"name": "Auras Insurance", "url": "https://ad.admitad.com/g/yourlink2"},
    {"name": "EKTA Insurance", "url": "https://ad.admitad.com/g/yourlink3"},
]

# === Авторизация ===
def get_access_token():
    data = {
        "grant_type": "client_credentials",
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "scope": "public_data"
    }
    r = requests.post(TOKEN_URL, data=data)
    r.raise_for_status()
    return r.json()["access_token"]

# === Получение трендов TikTok ===
def get_tiktok_trends():
    trends = [
        "Как инвестировать 5€ и заработать 100€",
        "3 ошибки новичков в финансах",
        "Как начать копить с нуля в 2025 году",
        "Секрет богатых: правило 50/30/20"
    ]
    random.shuffle(trends)
    return trends[:3]

# === Генерация постов ===
def generate_post(trend, offer):
    text = f"""
💸 {trend}

Проверь {offer['name']} — один из лучших финансовых сервисов 2025 года.
Заработай или сэкономь прямо сейчас 👉 {offer['url']}
#финансы #инвестиции #пассивныйдоход #moneytips
"""
    return text.strip()

# === Главный цикл ===
def run_bot():
    token = get_access_token()
    print("✅ Бот запущен:", datetime.now().strftime("%d.%m.%Y %H:%M:%S"))
    while True:
        trends = get_tiktok_trends()
        for offer in OFFERS:
            for trend in trends:
                post = generate_post(trend, offer)
                print("\n-----------------------------")
                print(post)
                print("-----------------------------\n")
                # Здесь можно добавить авто-публикацию в Instagram/TikTok через API или Selenium
                time.sleep(random.randint(10, 20))
        time.sleep(3600 * 12)  # запуск каждые 12 часов

if __name__ == "__main__":
    run_bot()
