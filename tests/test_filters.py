from app.filters import loans_of

def test_two_loans_of_maria():
    loans = [
        {"title": "White Nights", "member": "giorgos", "days_kept": 15},
        {"title": "Metamorphosis", "member": "charis", "days_kept": 5},
        {"title": "Animal Farm", "member": "bessy", "days_kept": 10}
    ]

    assert [l["title"] for l in loans_of(loans, "giorgos")] == [
        "White Nights", "Animal Farm"
    ]

def test_member_with_no_loans():
    loans = [
        {"title": "Metamorphosis", "member": "charis", "days_kept": 5}
    ]

    assert loans_of(loans, "petros") == []

def test_empty_list():
    assert loans_of([], "giorgos") == []