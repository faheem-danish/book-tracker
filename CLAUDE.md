# Book tracker

Collect book prices from `books.toscrape.com` with Firecrawl MCP and report on them locally. This assignment uses Codex, which reads `AGENTS.md`.

## Common commands

- Run the report with `uv run python report.py`.
- Run the tests with `uv run pytest`.

## Data collection rules

- Scrape only `books.toscrape.com`. Map the site before scraping category pages. Ask before crawling the whole site.
- Store prices in pounds as JSON numbers.
- Keep the Firecrawl API key in your shell or private Codex MCP settings. Never print it, log it, or put it in project files or commits.
