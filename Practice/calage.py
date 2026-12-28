from datetime import date

birth_year = int(input("Enter birth year: "))
birth_month = int(input("Enter birth month: "))
birth_day = int(input("Enter birth day: "))

today = date.today()
birthday = date(birth_year, birth_month, birth_day)

if birthday > today:
    print("Invalid birth date")
else:
    age = today.year - birthday.year

    if (today.month, today.day) < (birthday.month, birthday.day):
        age -= 1

    print("Your age is:", age)