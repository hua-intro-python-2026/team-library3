from app.rules import can_borrow_books

def test_member_can_borrow():
    assert can_borrow_books(3) == True

def test_member_has_maximum_books():
    assert can_borrow_books(5) == False

def test_member_has_no_books():
    assert can_borrow_books(0) == True

def test_negative_books():
    assert can_borrow_books(-1) == False

