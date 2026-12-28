arr = [2, 2, 1, 2, 3, 2, 2]

for num in set(arr):
    if arr.count(num) > len(arr) // 2:
        print("Majority Element:", num)
        break
else:
    print("No majority element")