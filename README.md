# Book tracker

Book tracker reports prices and ratings for 57 books in the Travel, Mystery, and Science categories of the Books to Scrape demo catalogue. The report runs locally from `books.json` and needs no API key.

## Run the report and tests

From the project directory, with `uv` installed, run:

```sh
uv run python report.py
uv run pytest
```

The report shows the book count, average price, cheapest book, number of 5-star books, and count and average price per category. If `books.json` is missing, restore it from the repository or collect the catalogue again.

## Refresh the catalogue with Codex

1. Start Codex in this directory and use `/mcp` to check that the Firecrawl server is available. Configure the Firecrawl API key in your private Codex settings if needed.
2. Ask Codex to run `firecrawl_map` on `https://books.toscrape.com` and identify the Travel, Mystery, and Science category URLs.
3. Ask Codex to use `firecrawl_scrape` with `rawHtml` on those category pages. Follow the **next** link within Mystery to collect its remaining books. The four source pages are [Travel](https://books.toscrape.com/catalogue/category/books/travel_2/index.html), [Mystery page 1](https://books.toscrape.com/catalogue/category/books/mystery_3/index.html), [Mystery page 2](https://books.toscrape.com/catalogue/category/books/mystery_3/page-2.html), and [Science](https://books.toscrape.com/catalogue/category/books/science_22/index.html).
4. Ask Codex to save a JSON list to `books.json` with exactly `title`, `category`, `price`, `rating`, and `in_stock` for each book. Use the book link's `title` attribute for the full title, the category heading, the listed price in pounds as a number, the `star-rating` class as an integer from 1 to 5, and the availability text as a boolean.
5. Check the page counts and compare sample books against the live pages. Run the report and tests after replacing `books.json`.

## Catalogue checks

The browser counts matched the JSON counts: 11 Travel, 32 Mystery (20 on page 1 and 12 on page 2), and 14 Science. All 57 rows matched the browser across the five fields. The table records three examples per category.

| Category | Full title | Price | Rating | In stock |
| --- | --- | ---: | ---: | --- |
| Travel | It's Only the Himalayas | £45.17 | 2 | true |
| Travel | Full Moon over Noah’s Ark: An Odyssey to Mount Ararat and Beyond | £49.43 | 4 | true |
| Travel | The Road to Little Dribbling: Adventures of an American in Britain (Notes From a Small Island #2) | £23.21 | 1 | true |
| Mystery | Sharp Objects | £47.82 | 4 | true |
| Mystery | The Mysterious Affair at Styles (Hercule Poirot #1) | £24.80 | 4 | true |
| Mystery | 1st to Die (Women's Murder Club #1) | £53.98 | 1 | true |
| Science | The Most Perfect Thing: Inside (and Outside) a Bird's Egg | £42.96 | 4 | true |
| Science | Immunity: How Elie Metchnikoff Changed the Course of Modern Medicine | £57.36 | 5 | true |
| Science | The Selfish Gene | £29.45 | 1 | true |

The first pass gathered 20 Mystery books. Firecrawl returned an absolute **next** URL, and following it added the remaining 12. Reading the link's `title` attribute preserved titles that are shortened in the storefront.
