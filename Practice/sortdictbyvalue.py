marks = {
    "Rahul": 85,
    "Priya": 92,
    "Amit": 78,
    "Sneha": 88
}

result = dict(sorted(marks.items(), key=lambda x: x[1]))

print("Sorted Dictionary:", result)