from datetime import date

date1 = input("Enter first date (YYYY-MM-DD): ")
date2 = input("Enter second date (YYYY-MM-DD): ")

d1 = date.fromisoformat(date1)
d2 = date.fromisoformat(date2)

difference = abs((d2 - d1).days)

print("Difference in days:", difference)