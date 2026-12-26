numbers = [10, 45, 20, 80, 60, 80]

unique = list(set(numbers))
unique.sort()

if len(unique) >= 2:
    print("Second largest:", unique[-2])
else:
    print("Second largest does not exist")