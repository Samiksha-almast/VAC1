class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def __add__(self, other):
        return self.marks + other.marks

    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)

s1 = Student("Rahul", 80)
s2 = Student("Priya", 90)

s1.display()
s2.display()

print("Combined Marks:", s1 + s2)