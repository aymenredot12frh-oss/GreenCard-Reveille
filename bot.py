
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
    API_URL,
    params=params,
    headers={
        "User-Agent": "GreenCardMonitor/1.0"
    },
    timeout=30
)

response.raise_for_status()
data = response.json()
