str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

s1 = sorted(str1.replace(" ", "").lower())
s2 = sorted(str2.replace(" ", "").lower())

if s1 == s2:
    print("Anagram")
else:
    print("Not Anagram")