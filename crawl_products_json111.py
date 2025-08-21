import asyncio
from crawl4ai import *
from datetime import datetime
import json
import re

SITE_URL = "https://mrfluffyfriend.com/collections/anxiety-relieving-products"

async def main():
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url=SITE_URL,
            strategy="bfs",
            max_pages=10
        )

        try:
            products = json.loads(result.markdown)
        except Exception as e:
            print("Still not valid JSON, fallback to markdown:", e)
            products = {"raw": result.markdown}

        # Save to file
        filename = f"output/products_1_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.json"
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(products, f, indent=2, ensure_ascii=False)

        print(f"Saved extracted products to {filename}")

if __name__ == "__main__":
    asyncio.run(main())
