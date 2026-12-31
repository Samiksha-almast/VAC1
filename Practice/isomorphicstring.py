s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

mapping = {}
used = set()
valid = True

if len(s1) != len(s2):
    valid = False
else:
    for a, b in zip(s1, s2):
        if a in mapping:
            if mapping[a] != b:
                valid = False
                break
        elif b in used:
            valid = False
            break
        else:
            mapping[a] = b
            used.add(b)

print("Isomorphic" if valid else "Not Isomorphic")