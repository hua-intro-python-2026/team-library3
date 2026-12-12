def loans_of(loans, member):
    """Return a new list with the loans of member, in the same order."""
    result = []
    
    for loan in loans:
        if loan["member"] == member:
            result.append(loan)
    
    return result