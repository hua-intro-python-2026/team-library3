from app.stats import total_late_fees


def test_total_fees_for_our_books():
    loans = [
        {"title": "White Nights", "member": "giorgos", "days_kept": 15},
        {"title": "Metamorphosis", "member": "charis", "days_kept": 5},
        {"title": "Animal Farm", "member": "bessy", "days_kept": 10},
    ]

    assert total_late_fees(loans, 10) == 1.00


def test_no_late_fees():
    loans = [
        {"title": "Metamorphosis", "member": "charis", "days_kept": 5},
        {"title": "Animal Farm", "member": "bessy", "days_kept": 10},
    ]

    assert total_late_fees(loans, 10) == 0.00


def test_maximum_fee_is_five_euros():
    loans = [
        {"title": "White Nights", "member": "giorgos", "days_kept": 40},
    ]

    assert total_late_fees(loans, 10) == 5.00


def test_empty_list():
    assert total_late_fees([], 10) == 0.00