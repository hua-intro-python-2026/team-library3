"""Load and save the team's records in data/records.csv."""

import csv


def save_records(records, path):
    """Write records to a CSV file and return the number of records written."""

    records = list(records)

    fieldnames = ["title", "member", "days_kept"]

    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)

    return len(records)


def load_records(path):
    """Return the records in the CSV file at path; skip rows whose numbers cannot be converted."""

    records = []

    numeric_fields = {
        "days_kept", "quantity", "price", "kwh",
        "children", "income", "seats", "booked",
        "start", "end"
    }

    with open(path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                for field in numeric_fields:
                    if field in row and row[field] is not None:
                        value = row[field].strip()

                        if value == "":
                            raise ValueError

                        try:
                            row[field] = int(value)
                        except ValueError:
                            row[field] = float(value)

                records.append(row)

            except ValueError:
                continue

    return records