from report import average_price, category_summary, cheapest_book, count_five_star_books


BOOKS = [
    {"title": "A Train North", "category": "Travel", "price": 12.0, "rating": 5, "in_stock": True},
    {"title": "Island Walks", "category": "Travel", "price": 18.0, "rating": 3, "in_stock": True},
    {"title": "The Night Sky", "category": "Science", "price": 6.0, "rating": 4, "in_stock": False},
]


def test_average_price():
    assert average_price(BOOKS) == 12.0


def test_cheapest_book():
    assert cheapest_book(BOOKS) == BOOKS[2]


def test_count_five_star_books():
    assert count_five_star_books(BOOKS) == 1


def test_count_with_no_five_star_books():
    assert count_five_star_books(BOOKS[1:]) == 0


def test_category_summary():
    assert category_summary(BOOKS) == {"Science": (1, 6.0), "Travel": (2, 15.0)}
