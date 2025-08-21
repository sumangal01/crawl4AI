import asyncio
import json
import re
from crawl4ai import *

SITE_URL = "https://www.seattlenewmedia.com/blog/custom-website-design-vs-template-pros-cons"

async def main():
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(url=SITE_URL)

        markdown_text = result.markdown.strip() if result.markdown else ""

        # Split sections by markdown headings
        sections = re.split(r"(?:^|\n)(#+ .*)", markdown_text)

        data = {"url": SITE_URL}
        section_counter = 1

        for part in sections:
            part = part.strip()
            if not part:
                continue

            # If it's a heading, use it as a section name
            if part.startswith("#"):
                section_title = part.lstrip("#").strip()
                current_key = section_title
            else:
                # Store section text
                key = f"section {section_counter}"
                data[key] = part
                section_counter += 1

        # Save JSON
        with open("output/content_sections.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

        print("Saved structured content to content_sections.json")

if __name__ == "__main__":
    asyncio.run(main())
