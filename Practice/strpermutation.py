from itertools import permutations

text = input("Enter a string: ")

result = set(permutations(text))

print("Permutations:")

for item in sorted(result):
    print("".join(item))