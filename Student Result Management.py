
students = []

n = int(input("Enter number of students: "))

for i in range(n):
    print("\nEnter details of student", i + 1)

    name = input("Enter name: ")
    age = int(input("Enter age: "))

    english = float(input("English marks: "))
    python = float(input("Python marks: "))
    maths = float(input("Maths marks: "))

    total = english + python + maths
    percentage = (total / 300) * 100

    student = {
        "name": name,
        "age": age,
        "total": total,
        "percentage": percentage
    }

    students.append(student)

# Display all report cards

print("\n====== ALL STUDENT REPORTS ======")

for student in students:
    print("\nName:", student["name"])
    print("Age:", student["age"])
    print("Total:", student["total"], "/ 300")
    print("Percentage:", student["percentage"], "%")

# Find highest and lowest marks

topper = students[0]
lowest = students[0]

for student in students:
    if student["total"] > topper["total"]:
        topper = student

    if student["total"] < lowest["total"]:
        lowest = student

print("\n====== CLASS RESULT ======")

print("Highest Marks:", topper["name"],
      "-", topper["total"])

print("Lowest Marks:", lowest["name"],
      "-", lowest["total"])
