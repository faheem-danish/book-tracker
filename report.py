import json
from collections import defaultdict
from pathlib import Path
from statistics import mean


DATA_PATH = Path(__file__).with_name("books.json")


def average_price(books):
    return mean(book["price"] for book in books) if books else None


def cheapest_book(books):
    return min(books, key=lambda book: book["price"], default=None)


def count_five_star_books(books):
    return sum(book["rating"] == 5 for book in books)


def category_summary(books):
    categories = defaultdict(list)
    for book in books:
        categories[book["category"]].append(book)
    return {
        category: (len(category_books), average_price(category_books))
        for category, category_books in sorted(categories.items())
    }


def main():
    try:
        books = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print("books.json is missing. Restore it or follow the README to collect the catalogue again.")
        return

    print(f"Books: {len(books)}")
    average = average_price(books)
    cheapest = cheapest_book(books)
    if cheapest is None:
        print("Average price: unavailable")
        print("Cheapest book: unavailable")
    else:
        print(f"Average price: £{average:.2f}")
        print(f"Cheapest book: {cheapest['title']} (£{cheapest['price']:.2f})")
    print(f"5-star books: {count_five_star_books(books)}")
    for category, (count, average) in category_summary(books).items():
        print(f"{category}: {count} books, £{average:.2f} average")


if __name__ == "__main__":
    main()
