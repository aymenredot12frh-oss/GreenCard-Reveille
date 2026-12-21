
import os
import requests
from html.parser import HTMLParser

BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

URLS = [
    "https://travel.state.gov/content/travel/en/us-visas/immigrate/diversity-visa-program-entry.html",
    "https://travel.state.gov/content/travel/en/News/visas-news.html"
]

def get_text(url):
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    class TextParser(HTMLParser):
        def __init__(self):
            super().__init__()
            self.parts = []

        def handle_data(self, data):
            self.parts.append(data)

    parser = TextParser()
    parser.feed(response.text)
    return " ".join(parser.parts).lower()

def main():
    keywords = [
        "dv-2028",
        "entries will be accepted",
        "entry period"
    ]

    found = False

    for url in URLS:
        try:
            page = get_text(url)

            if all(word in page for word in keywords):
                found = True
                break

        except Exception as error:
            print("Check failed:", error)

    if found:
        message = (
            "🇺🇸 Green Card Alert!\n\n"
            "Check the official DV-2028 registration information.\n"
            "Open the official website:\n"
            "https://dvprogram.state.gov/"
        )

        requests.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
            data={"chat_id": CHAT_ID, "text": message},
            timeout=20
        ).raise_for_status()

    print("Monitoring completed.")

if __name__ == "__main__":
    main()
response = requests.post(
    f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
    data={
        "chat_id": CHAT_ID,
        "text": "✅ Green Card Bot is connected!"
    },
    timeout=20
)

print(response.status_code)
print(response.text)
