import requests
from bs4 import BeautifulSoup
import json

base_url = "https://www.shl.com"

data = []

# Loop through pages
# Each page increases by 12
for start in range(0, 400, 12):

    url = f"https://www.shl.com/products/product-catalog/?start={start}&type=1"

    print("Scraping:", url)

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers)

    soup = BeautifulSoup(response.text, "html.parser")

    links = soup.find_all("a")

    for link in links:

        text = link.get_text(strip=True)
        href = link.get("href")

        if href and "/products/product-catalog/view/" in href:

            item = {
                "name": text,
                "url": base_url + href
            }

            if item not in data:
                data.append(item)

print("Total assessments:", len(data))

# Save to JSON
with open("catalog.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4)

print("catalog.json saved successfully")