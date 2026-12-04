from datetime import date

promised = date(2018, 1, 10)
delivered = date(2018, 1, 12)

days_late = (delivered - promised).days

print("Days late:", days_late)
print("At least three days late:", days_late >= 3)