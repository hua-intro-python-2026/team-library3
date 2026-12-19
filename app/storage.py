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