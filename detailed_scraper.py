import requests
from bs4 import BeautifulSoup
import json
import time

# Load existing catalog
with open("catalog.json", "r", encoding="utf-8") as f:
    catalog = json.load(f)

headers = {
    "User-Agent": "Mozilla/5.0"
}

detailed_data = []

for index, item in enumerate(catalog):

    print(f"Scraping {index + 1}/{len(catalog)}")

    url = item["url"]

    try:
        response = requests.get(url, headers=headers)

        soup = BeautifulSoup(response.text, "html.parser")

        # Get full page text
        text = soup.get_text(separator=" ", strip=True)

        # Try finding paragraphs
        paragraphs = soup.find_all("p")

        description = " ".join(
            [p.get_text(strip=True) for p in paragraphs[:5]]
        )

        detailed_item = {
            "name": item["name"],
            "url": item["url"],
            "description": description,
            "page_text": text[:3000]
        }

        detailed_data.append(detailed_item)

        time.sleep(1)

    except Exception as e:
        print("Error:", e)

# Save detailed catalog
with open("detailed_catalog.json", "w", encoding="utf-8") as f:
    json.dump(detailed_data, f, indent=4)

print("Detailed catalog saved successfully")