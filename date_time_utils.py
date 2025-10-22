from datetime import date, timedelta
from typing import Optional

def get_days_between(date1: date, date2: date) -> int:
    """
    Calculates the number of days between two date objects.
    The result is always a positive integer.
    """
    # Calculate the absolute difference (timedelta)
    delta = abs(date1 - date2)
    return delta.days

def is_weekend(target_date: date) -> bool:
    """
    Checks if a given date falls on a Saturday or Sunday.
    (Monday=0, Sunday=6)
    """
    # weekday() returns 5 for Saturday, 6 for Sunday
    return target_date.weekday() >= 5

def get_business_days(start_date: date, end_date: date) -> Optional[int]:
    """
    Calculates the number of business days (Mon-Fri) between two dates (inclusive).
    Returns None if start_date is after end_date.
    """
    if start_date > end_date:
        return None

    business_days = 0
    current_date = start_date
    
    # Iterate through each day from start to end (inclusive)
    while current_date <= end_date:
        if not is_weekend(current_date):
            business_days += 1
        
        # Move to the next day
        current_date += timedelta(days=1)
        
    return business_days

# --- Example Usage ---

# Define two example dates
today = date.today()
future_date = date(today.year, 12, 25) # Christmas Day this year

print(f"Today's Date: {today}")
print(f"Target Date: {future_date}")

# 1. Calculate total days difference
days_diff = get_days_between(today, future_date)
print(f"\nTotal days until Christmas: {days_diff} days.")

# 2. Check a specific date for weekend status
example_date = date(2025, 10, 25) # Saturday
print(f"Is {example_date} a weekend? {is_weekend(example_date)}") # True

# 3. Calculate business days
start_work = date(2025, 10, 20) # Monday
end_work = date(2025, 10, 31)   # Friday
b_days = get_business_days(start_work, end_work)
print(f"\nBusiness days from {start_work} to {end_work}: {b_days} days.")
# The period covers 12 days (2 full weeks), 10 of which are business days.
