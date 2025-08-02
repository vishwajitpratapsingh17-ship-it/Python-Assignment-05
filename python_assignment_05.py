student_marks = {
    "Aman": 85,
    "Priya": 92,
    "Vikram": 78,
    "Ravi": 90,
    "Sara": 88
}

student_name = input("Enter the student's name: ")

if student_name in student_marks:
    print(f"{student_name}'s marks: {student_marks[student_name]}")
else:
    print("Student not found.")
