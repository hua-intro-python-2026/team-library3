
def can_borrow_books(current_books):
    """
    Checks if a library member can borrow another book.

    A member can borrow a new book if they
    currently have fewer than 5 books.

    The maximum number of borrowed books is 5.
    Negative numbers are invalid.
    """

    if current_books < 0:
        return False

    if current_books < 5:
        return True
    else:
        return False
