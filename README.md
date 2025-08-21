pip install -U crawl4ai

crawl4ai-setup

crawl4ai-doctor
(This will check if everything (including dependencies like Playwright) is installed correctly.)

Create a file, for example test_crawl.py (enter code)

run python test_crawl.py

--------------------------

#Use the CLI directly

Basic crawl with markdown output:

crwl https://www.nbcnews.com/business -o markdown


Deep crawl with BFS strategy, max 10 pages:

crwl https://docs.crawl4ai.com --deep-crawl bfs --max-pages 10


Ask an LLM to extract specific data:

crwl https://www.example.com/products -q "Extract all product prices"

