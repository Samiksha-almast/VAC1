with open("student.txt", "w") as file:
    file.write("Welcome to Python Programming")

with open("student.txt", "r") as file:
    data = file.read()

print(data)