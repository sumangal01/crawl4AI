# crawl_content.py
import asyncio
from crawl4ai import *
from datetime import datetime
from bs4 import BeautifulSoup

SITE_URL = "https://nextige.com/"

async def main():
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(url=SITE_URL)

        # Get HTML
        html_content = result.html

        # Convert HTML → plain text
        soup = BeautifulSoup(html_content, "html.parser")
        text_content = soup.get_text(separator="\n", strip=True)

        # Save plain text to file
        filename = f"output/content_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.txt"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(text_content)

        print(f"Saved plain text content to {filename}")

if __name__ == "__main__":
    asyncio.run(main())
