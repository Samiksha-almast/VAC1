start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

for num in range(start, end + 1):
    if num < 0:
        continue

    power = len(str(num))
    total = sum(int(digit) ** power for digit in str(num))

    if total == num:
        print(num)