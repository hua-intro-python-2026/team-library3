"""Load and save the team's records in data/records.csv."""

import csv


def save_records(records, path):
    """Write records to a CSV file and return the number of records written."""
    
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["title", "member", "days_kept"]
        )

        writer.writeheader()
        writer.writerows(records)

    return len(records)