from itertools import product

a = [1, 2, 3]
b = ['A', 'B']

result = list(product(a, b))

print("Cartesian Product:")

for item in result:
    print(item)