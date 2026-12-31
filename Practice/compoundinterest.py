principal = float(input("Enter principal: "))
rate = float(input("Enter annual rate: "))
time = float(input("Enter time in years: "))

amount = principal * (1 + rate / 100) ** time

compound_interest = amount - principal

print("Compound Interest:", round(compound_interest, 2))
print("Total Amount:", round(amount, 2))