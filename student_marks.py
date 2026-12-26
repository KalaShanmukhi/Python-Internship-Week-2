names = ["Anu", "Ravi", "Sita", "Kiran", "Meena",
         "Arjun", "Divya", "Rahul", "Pooja", "Vikram"]
marks = [85, 90, 65, 78, 95, 45, 88, 72, 60, 80]

average = sum(marks) / len(marks)

topper = marks.index(max(marks))
lowest = marks.index(min(marks))

above_average = 0

for mark in marks:
    if mark > average:
        above_average = above_average + 1

print("Topper:", names[topper], "-", marks[topper])
print("Lowest Scorer:", names[lowest], "-", marks[lowest])
print("Class Average:", average)
print("Students Above Average:", above_average)
