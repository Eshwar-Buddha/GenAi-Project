import os
from firecrawl import FirecrawlApp
from dotenv import load_dotenv

load_dotenv()

def web_search(query: str):
    app = FirecrawlApp(api_key=os.getenv("FIRE_CRAWL_API_KEY"))
    return app.search(query)