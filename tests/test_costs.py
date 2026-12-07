from app.costs import replacement_fee

def test_normal_replacement_fee():
    assert replacement_fee(10) == 5.00

def test_minimum_fee():
    assert replacement_fee(2) == 2.00

def test_high_book_price():
    assert replacement_fee(30) == 15.00

def test_negative_price():
    assert replacement_fee(-5) == 0.0