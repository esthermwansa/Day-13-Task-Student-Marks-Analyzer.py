# student_marks.py

# Step 1: Store 5 student names and their marks in two lists
students = ["Alice", "Bob", "Charlie", "David", "Eve"]
marks = [85, 92, 78, 88, 95]

# Step 2: Function to assign grades
def get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

# Step 3: Print summary table
print("Student Marks & Grades Summary:\n")
for i in range(len(students)):
    grade = get_grade(marks[i])
    print(f"{students[i]}: {marks[i]} – Grade {grade}")

# Step 4: Calculate and print average marks
average = sum(marks) / len(marks)
print(f"\nAverage marks: {average:.1f}")
