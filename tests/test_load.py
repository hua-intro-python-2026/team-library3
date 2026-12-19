from app.storage import load_records


def test_load_records_reads_rows(tmp_path):
    file = tmp_path / "records.csv"
    file.write_text(
        "title,member,days_kept\n"
        "White Nights,giorgos,15\n"
        "Metamorphosis,charis,5\n"
        "Animal Farm,bessy,10\n"
        "1984,petros,8\n",
        encoding="utf-8"
    )

    records = load_records(file)

    assert len(records) == 4
    assert records[0] == {
        "title": "White Nights",
        "member": "giorgos",
        "days_kept": 15
    }
    assert records[1] == {
        "title": "Metamorphosis",
        "member": "charis",
        "days_kept": 5
    }
    assert records[2] == {
        "title": "Animal Farm",
        "member": "bessy",
        "days_kept": 10
    }
    assert records[3] == {
        "title": "1984",
        "member": "petros",
        "days_kept": 8
    }


def test_load_records_empty_file(tmp_path):
    file = tmp_path / "records.csv"
    file.write_text("title,member,days_kept\n", encoding="utf-8")

    assert load_records(file) == []


def test_load_records_skips_invalid_days(tmp_path):
    file = tmp_path / "records.csv"
    file.write_text(
        "title,member,days_kept\n"
        "White Nights,giorgos,abc\n"
        "Metamorphosis,charis,5\n",
        encoding="utf-8"
    )

    records = load_records(file)

    assert len(records) == 1
    assert records[0]["title"] == "Metamorphosis"
    assert records[0]["member"] == "charis"
    assert records[0]["days_kept"] == 5


def test_load_records_no_rows(tmp_path):
    file = tmp_path / "records.csv"
    file.write_text("", encoding="utf-8")

    assert load_records(file) == []