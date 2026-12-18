from datetime import date
START_DATE = date(2026,12,18)
TOTAL_DAYS = 90
name = "Manashwii!!"
day = (date.today() - START_DATE).days + 1
if day < 1:
    print(f"Hello, {name}! Your 90 days haven't started yet.")
elif day <= TOTAL_DAYS:
    print(f"Hello, {name}! Day {day} of {TOTAL_DAYS}.")
elif day == TOTAL_DAYS:
    print(f"Hello, {name}! You are on the last day of your journey!!!")
else:
    print(f"Hello, {name}! You finished all {TOTAL_DAYS} days. Keep going!")