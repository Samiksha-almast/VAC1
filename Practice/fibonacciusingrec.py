def fibonacci(n):
    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


n = int(input("Enter position: "))

if n < 0:
    print("Invalid position")
else:
    print("Fibonacci Number:", fibonacci(n))