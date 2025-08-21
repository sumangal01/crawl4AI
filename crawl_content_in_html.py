import asyncio
from crawl4ai import *

SITE_URL = "https://www.seattlenewmedia.com/blog/custom-website-design-vs-template-pros-cons"

async def main():
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(url=SITE_URL)

        html_content = result.html.strip() if result.html else ""

        # Save full HTML
        with open("output/full_page.html", "w", encoding="utf-8") as f:
            f.write(html_content)

        print("Saved full HTML content to OUTPUT_full_page.html")

if __name__ == "__main__":
    asyncio.run(main())
