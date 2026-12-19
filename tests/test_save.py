import csv
from app.storage import save_records


SAMPLE = [
    {"title": "White Nights", "member": "giorgos", "days_kept": 15},
    {"title": "Metamorphosis", "member": "charis", "days_kept": 5},
    {"title": "Animal Farm", "member": "bessy", "days_kept": 10},
    {"title": "1984", "member": "petros", "days_kept": 8},
]


def test_save_records_writes_all_records(tmp_path):
    path = tmp_path / "records.csv"

    result = save_records(SAMPLE, path)

    assert result == 4
    assert path.exists()

    with path.open(encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    assert reader.fieldnames == ["title", "member", "days_kept"]
    assert len(rows) == 4
    assert rows[0]["title"] == "White Nights"
    assert rows[0]["member"] == "giorgos"
    assert rows[0]["days_kept"] == "15"


def test_save_records_with_empty_list(tmp_path):
    path = tmp_path / "empty.csv"

    result = save_records([], path)

    assert result == 0
    assert path.exists()

    with path.open(encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    assert reader.fieldnames == ["title", "member", "days_kept"]
    assert rows == []


def test_save_records_with_one_record(tmp_path):
    path = tmp_path / "single.csv"
    records = [
        {"title": "White Nights", "member": "giorgos", "days_kept": 15}
    ]

    result = save_records(records, path)

    assert result == 1
    assert path.exists()

    with path.open(encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    assert len(rows) == 1
    assert rows[0] == {
        "title": "White Nights",
        "member": "giorgos",
        "days_kept": "15",
    }