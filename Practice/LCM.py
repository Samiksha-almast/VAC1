a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a == 0 or b == 0:
    lcm = 0
else:
    x, y = abs(a), abs(b)

    while y:
        x, y = y, x % y

    lcm = abs(a * b) // x

print("LCM:", lcm)