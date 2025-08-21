import asyncio
from crawl4ai import *
from datetime import datetime

async def main():
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url="https://www.nbcnews.com/business",
        )

        # Generate filename with current date
        filename = f"output/crawl_output_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.md"

        # Save result to file
        with open(filename, "w", encoding="utf-8") as f:
            f.write(result.markdown)

        print(f"Crawl result saved to {filename}")

if __name__ == "__main__":
    asyncio.run(main())
