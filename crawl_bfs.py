# crawl_bfs.py
import asyncio
from crawl4ai import *
from datetime import datetime

SITE_URL= "https://docs.crawl4ai.com"

async def main():
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url=SITE_URL,
            strategy="bfs",
            max_pages=10
        )

        # Save to file
        filename = f"output/docs_bfs_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.md"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(result.markdown)

        print(f"Saved BFS crawl result to {filename}")

if __name__ == "__main__":
    asyncio.run(main())
