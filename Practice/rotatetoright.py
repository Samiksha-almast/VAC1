arr = [1, 2, 3, 4, 5]

k = int(input("Enter rotation count: "))
k = k % len(arr)

rotated = arr[-k:] + arr[:-k] if k else arr

print("Rotated List:", rotated)