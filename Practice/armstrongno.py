num = int(input("Enter a number: "))
temp = num
power = len(str(num))
total = 0

while temp > 0:
    digit = temp % 10
    total += digit ** power
    temp //= 10

if num == total:
    print("Armstrong Number")
else:
    print("Not Armstrong")