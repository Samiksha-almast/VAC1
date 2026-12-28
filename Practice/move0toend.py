arr = [0, 1, 0, 3, 12]

result = [x for x in arr if x != 0]
zeros = [x for x in arr if x == 0]

print("Result:", result + zeros)