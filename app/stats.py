
def total_late_fees(loans, allowed_days):
    """Return the total late fees for all loans."""

    total = 0

    for loan in loans:
        late_days = loan["days_kept"] - allowed_days

        if late_days > 0:
            fee = late_days * 0.20

            if fee > 5.00:
                fee = 5.00

            total = total + fee

    return round(total, 2)
