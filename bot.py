import time
import feedparser
import requests
import os
import threading

BOT_TOKEN = os.getenv("8367645781:AAEwJi8IRRnwNf1MABWiWHjXgMiU0hv6pE0")
CHAT_ID = os.getenv("983447462")

users = {}

def send(msg):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg})

# 👉 Tambahkan ini setelah fungsi send
send("✅ Bot aktif dan berjalan")

def get_updates():
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates"
    r = requests.get(url)
    return r.json()

def check_feeds():
    while True:
        try:
            for username in users:
                rss_url = f"https://nitter.net/{username}/rss"
                feed = feedparser.parse(rss_url)

                if feed.entries:
                    latest = feed.entries[0].link

                    if users[username] != latest:
                        users[username] = latest
                        send(f"🚨 New Post from @{username}\n{latest}")

        except Exception as e:
            print(e)

        time.sleep(60)

def listen_commands():
    last_update_id = None

    while True:
        updates = get_updates()

        if updates["result"]:
            for update in updates["result"]:
                update_id = update["update_id"]

                if last_update_id is None or update_id > last_update_id:
                    last_update_id = update_id

                    if "message" in update:
                        text = update["message"].get("text", "")

                        if text.startswith("/add"):
                            username = text.split(" ")[1]
                            users[username] = ""
                            send(f"✅ @{username} berhasil ditambahkan")

        time.sleep(5)

threading.Thread(target=check_feeds).start()
listen_commands()
