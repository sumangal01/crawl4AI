import asyncio
from crawl4ai import *
from datetime import datetime

SITE_URL= "https://www.nbcnews.com/business"

async def main():
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url=SITE_URL,
        )

        # Save to file
        filename = f"output/business_markdown_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.md"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(result.markdown)

        print(f"Saved crawl result to {filename}")

if __name__ == "__main__":
    asyncio.run(main())
