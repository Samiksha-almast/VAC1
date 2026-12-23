name = input("Enter student name: ")

marks = []

for i in range(5):
    mark = float(input(f"Enter subject {i + 1} marks: "))
    marks.append(mark)

total = sum(marks)
percentage = total / 5

print("\nStudent Name:", name)
print("Total Marks:", total)
print("Percentage:", percentage)

if percentage >= 90:
    print("Grade: A")
elif percentage >= 75:
    print("Grade: B")
elif percentage >= 60:
    print("Grade: C")
elif percentage >= 40:
    print("Grade: D")
else:
    print("Grade: Fail")