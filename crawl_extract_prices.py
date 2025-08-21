# crawl_extract_prices.py
import asyncio
from crawl4ai import *
from datetime import datetime

SITE_URL= "https://mrfluffyfriend.com/collections/anxiety-relieving-products"

async def main():
    
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url=SITE_URL,
            question="Extract all product prices"
        )

        # Save to file
        filename = f"output/product_prices_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.txt"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(result.markdown)

        print(f"Saved extracted prices to {filename}")

if __name__ == "__main__":
    asyncio.run(main())
