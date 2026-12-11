def apply_discount(total, percent):
    """Return the total after a percentage discount."""
    if percent > 100:
        percent = 100
    discounted = total - total * percent / 100
    return round(discounted)


def split_bill(total, people):
    """Split a bill evenly between people."""
    share = total / people
    return [share for _ in range(people)]
