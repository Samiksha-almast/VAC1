import csv

students = [
    ["Name", "Age", "Course"],
    ["Rahul", 22, "MCA"],
    ["Priya", 23, "MBA"],
    ["Amit", 21, "BCA"]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(students)

with open("students.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)