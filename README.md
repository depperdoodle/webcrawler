# webcrawler

An asynchronous Python web crawler that recursively crawls a website within a single domain, extracting page metadata (heading, first paragraph, outgoing links, and images) and writing the results to a JSON report.

## Features

- **Async crawling** — built on `aiohttp` and `asyncio` for concurrent page fetches
- **Configurable concurrency** — limit simultaneous requests with a semaphore
- **Page limit** — stop after a set number of pages
- **Same-domain scoping** — only follows links within the starting domain
- **URL normalization** — avoids re-crawling duplicate pages (handles trailing slashes, casing, scheme differences)
- **HTML parsing** — uses `BeautifulSoup` to pull the page heading (`h1`/`h2`), first paragraph, outgoing links, and image URLs
- **JSON report output** — writes a sorted `report.json` with the extracted data for every page crawled
- **Unit tested** — core parsing and URL-normalization logic covered by `unittest`

## Requirements

- Python >= 3.13
- Dependencies: `aiohttp`, `beautifulsoup4`, `requests`

## Installation

```bash
uv sync
```

Or with pip:

```bash
pip install -e .
```

## Usage

```bash
python main.py <base_url> <max_concurrency> <max_pages>
```

**Example:**

```bash
python main.py https://example.com 5 50
```

This crawls `example.com` with up to 5 concurrent requests, stopping after 50 pages, and writes the results to `report.json`.

## Output

`report.json` contains a list of page objects, sorted by URL:

```json
[
  {
    "url": "example.com/page",
    "heading": "Page Title",
    "first_paragraph": "The first paragraph of body text on the page.",
    "outgoing_links": ["https://example.com/other-page", "..."],
    "image_urls": ["https://example.com/image.png", "..."]
  }
]
```

## Testing

```bash
python -m unittest test_crawl.py
```

## Project structure

| File | Purpose |
|---|---|
| `main.py` | CLI entry point — parses arguments and kicks off the crawl |
| `crawl.py` | Core `AsyncCrawler` class, HTML parsing helpers, and URL normalization |
| `json_report.py` | Writes crawl results to a sorted JSON report |
| `test_crawl.py` | Unit tests for parsing and URL-normalization logic |
