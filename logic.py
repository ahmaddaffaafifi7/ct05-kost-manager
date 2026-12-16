from datetime import date
 
DUE_DAY = 10  # rent is due on the 10th of every month
 
 
def calculate_days_late(month, today):
    """Return how many days late a (year, month) is, never below 0."""
    year, month_number = month
    days = (today - date(year, month_number, DUE_DAY)).days
    # before the due date this is negative, but that doesn't mean late
    return max(0, days)
 
 
def calculate_late_fee(days_late, rent):
    """Return the late fee for one month of rent."""
    if days_late <= 3:
        return 0
    elif days_late <= 14:
        # 1% per day, and // keeps the result a whole number of rupiah
        return rent * days_late // 100
    else:
        # it stops at 15% so the fee can't get bigger than the rent
        return rent * 15 // 100
 
 
def get_payment_status(unpaid_count, days_late):
    """Return PAID, DUE or LATE for one tenant."""
    if unpaid_count == 0:
        return "PAID"
    elif days_late == 0:
        return "DUE"
    else:
        return "LATE"
 
 
def list_unpaid_months(check_in, paid_months, today):
    """Return the unpaid (year, month) tuples, from oldest to newest."""
    unpaid = []
    year = check_in.year
    month = check_in.month
    while (year, month) <= (today.year, today.month):
        if (year, month) not in paid_months:
            unpaid.append((year, month))
        month += 1
        if month > 12:  # after December we go to January of the next year
            month = 1
            year += 1
    return unpaid
