from scrapers.jumia import search_jumia
from scrapers.auchan import search_auchan
from database.db import SessionLocal
from database.models import ProductPrice

def compare_prices(keyword):
    session = SessionLocal()
    results = []
    for fn in (search_jumia, search_auchan):
        for p in fn(keyword):
            session.add(ProductPrice(**p))
            results.append(p)
    session.commit()
    session.close()
    return sorted(results, key=lambda x: x["price"])
