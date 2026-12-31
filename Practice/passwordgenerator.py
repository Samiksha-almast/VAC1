import random
import string

length = int(input("Enter password length: "))

characters = string.ascii_letters + string.digits + string.punctuation

if length < 1:
    print("Invalid password length")
else:
    password = ""

    for i in range(length):
        password += random.choice(characters)

    print("Generated Password:", password)import random
import string

length = int(input("Enter password length: "))

characters = string.ascii_letters + string.digits + string.punctuation

if length < 1:
    print("Invalid password length")
else:
    password = ""

    for i in range(length):
        password += random.choice(characters)

    print("Generated Password:", password)