def replacement_fee(book_price):
    """
    Calculates the replacement fee for a lost book.

    The member pays 50% of the original book price.
    The minimum replacement fee is 2 euros.
    Negative prices are invalid.
    """

    if book_price < 0:
        return 0.0

    fee = book_price * 0.50

    if fee < 2.00:
        fee = 2.00

    return round(fee, 2)


