import math

def jump_search(arr, target):
    n = len(arr)
    step = int(math.sqrt(n))
    prev = 0

    while prev < n and arr[min(step, n) - 1] < target:
        prev = step
        step += int(math.sqrt(n))

        if prev >= n:
            return -1

    while prev < min(step, n):
        if arr[prev] == target:
            return prev
        prev += 1

    return -1


arr = list(map(int, input("Enter sorted numbers: ").split()))
target = int(input("Enter element to search: "))

result = jump_search(arr, target)

if result == -1:
    print("Element not found")
else:
    print("Element found at index:", result)