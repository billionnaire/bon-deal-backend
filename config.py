import os
from dotenv import load_dotenv
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///prices.db")
REQUEST_TIMEOUT = 10
SCRAPING_DELAY = 2
