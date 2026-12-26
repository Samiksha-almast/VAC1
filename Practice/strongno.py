import math

num = int(input("Enter a number: "))
temp = num
total = 0

while temp > 0:
    digit = temp % 10
    total += math.factorial(digit)
    temp //= 10

if num >= 0 and total == num:
    print("Strong Number")
else:
    print("Not a Strong Number")