import requests
from bs4 import BeautifulSoup
from config import REQUEST_TIMEOUT
import re

HEADERS = {"User-Agent": "Mozilla/5.0"}

def search_jumia(keyword):
    url = f"https://www.jumia.ci/catalog/?q={keyword}"
    try:
        r = requests.get(url, headers=HEADERS, timeout=REQUEST_TIMEOUT)
    except requests.RequestException:
        return []
    soup = BeautifulSoup(r.text, "lxml")
    products = []
    for item in soup.select("article.prd"):
        try:
            products.append({
                "site": "Jumia CI",
                "title": item.select_one("h3.name").text.strip(),
                "price": int(re.sub(r"[^0-9]", "", item.select_one("div.prc").text) or 0),
                "link": "https://www.jumia.ci" + item.a["href"]
            })
        except:
            pass
    return products
