import asyncio
from crawl4ai import *
from datetime import datetime
from bs4 import BeautifulSoup
import json
from urllib.parse import urljoin

BASE_URL = "https://mrfluffyfriend.com"
SITE_URL = "https://mrfluffyfriend.com/collections/anxiety-relieving-products"

async def main():
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(url=SITE_URL)

        soup = BeautifulSoup(result.html, "html.parser")

        products = []
        for item in soup.select(".grid.grid--view-items .grid__item"):  # Shopify product container
            title_tag = item.select_one(".product-card__title")
            link_tag = item.select_one(".grid-view-item__link")
            regular_price = item.select_one(".price__regular .price-item--regular")
            sale_price = item.select_one(".price__sale .price-item--sale")
            compare_price = item.select_one(".price__sale .price-item--regular") 

            products.append({
                "title": title_tag.get_text(strip=True) if title_tag else None,
                "regular_price": regular_price.get_text(strip=True) if regular_price else None,
                "sale_price": sale_price.get_text(strip=True) if sale_price else None,
                "compare_price": compare_price.get_text(strip=True) if compare_price else None,
                "product_url": urljoin(BASE_URL, link_tag["href"]) if link_tag else None
            })

        filename = f"output/products.json"
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(products, f, indent=2, ensure_ascii=False)

        print(f"Saved {len(products)} products to {filename}")

if __name__ == "__main__":
    asyncio.run(main())
