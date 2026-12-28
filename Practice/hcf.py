from math import gcd

numbers = list(map(int, input("Enter numbers separated by space: ").split()))

if numbers:
    result = abs(numbers[0])

    for num in numbers[1:]:
        result = gcd(result, abs(num))

    print("HCF:", result)
else:
    print("Please enter numbers")