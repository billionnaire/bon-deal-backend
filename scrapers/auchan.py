import requests
from bs4 import BeautifulSoup
from config import REQUEST_TIMEOUT
import re

def search_auchan(keyword):
    url = f"https://www.auchan.ci/recherche?q={keyword}"
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        r = requests.get(url, headers=headers, timeout=REQUEST_TIMEOUT)
    except requests.RequestException:
        return []
    soup = BeautifulSoup(r.text, "html.parser")
    products = []
    for item in soup.select(".product-item"):
        try:
            price_text = item.select_one(".price").text
            digits = re.sub(r"[^0-9]", "", price_text)
            products.append({
                "site": "Auchan CI",
                "title": item.select_one(".product-title").text.strip(),
                "price": int(digits) if digits else 0,
                "link": item.a["href"]
            })
        except:
            pass
    return products
