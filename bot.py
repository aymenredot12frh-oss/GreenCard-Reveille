
import os
import requests

API_URL = "https://www.federalregister.gov/api/v1/documents.json"

def check_dv2028():
    params = {
        "conditions[term]": "Diversity Visa",
        "per_page": 100,
        "order": "newest"
    }

    headers = {
    "User-Agent": "Mozilla/5.0 (compatible; GreenCardMonitor/1.0)",
    "Accept": "text/html,application/xhtml+xml",
    "Accept-Language": "en-US,en;q=0.9"
}

response = requests.get(
    url,
    headers=headers,
    timeout=30
)

    response.raise_for_status()
    data = response.json()

    documents = data.get("results", data.get("documents", []))

    print("Federal Register API connected!")
    print("Documents found:", len(documents))

    for doc in documents:
        title = doc.get("title", "")
        abstract = doc.get("abstract", "")
        text = (title + " " + abstract).lower()

        print("Document:", title)
        print("Date:", doc.get("publication_date", "Unknown"))

        if (
            ("dv-2028" in text or
             ("2028" in text and "diversity visa" in text))
            and
            any(word in text for word in
                ["registration", "entry period", "entries"])
        ):
            print("POTENTIAL DV-2028 ANNOUNCEMENT")
            print("Link:", doc.get("html_url", ""))

def main():
    try:
        check_dv2028()
    except Exception as error:
        print("Monitoring error:", error)
        raise

if __name__ == "__main__":
    main()
