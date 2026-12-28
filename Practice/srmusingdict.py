students = {}

n = int(input("Enter number of students: "))

for i in range(n):
    name = input("Enter student name: ")
    marks = float(input("Enter marks: "))

    students[name] = marks

print("\nStudent Results")

for name, marks in students.items():
    if marks >= 40:
        result = "Pass"
    else:
        result = "Fail"

    print(name, ":", marks, "-", result)