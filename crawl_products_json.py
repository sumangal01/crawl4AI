# crawl_products_json.py
import asyncio
from crawl4ai import *
from datetime import datetime
import json

SITE_URL = "https://mrfluffyfriend.com/collections/anxiety-relieving-products"

async def main():
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url=SITE_URL,
            question=(
                "Extract all product details in JSON format with fields: "
                "title, price, sale_price (if any), original_price, and product_url"
            ),
            output_format="json"
        )

        # Parse JSON safely
        try:
            products = json.loads(result.extracted_content)
        except Exception:
            print("Extraction did not return valid JSON, falling back to markdown.")
            products = {"raw": result.markdown}

        # Save results to a JSON file with timestamp
        filename = f"output/products_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.json"
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(products, f, indent=2, ensure_ascii=False)

        print(f"Saved extracted products to {filename}")

if __name__ == "__main__":
    asyncio.run(main())
