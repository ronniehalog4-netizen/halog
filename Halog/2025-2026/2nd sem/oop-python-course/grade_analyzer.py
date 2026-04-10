student_name_rbh = input("Enter student name: ")

grade1_rbh = float(input("Enter grade for Subject 1: "))
grade2_rbh = float(input("Enter grade for Subject 2: "))
grade3_rbh = float(input("Enter grade for Subject 3: "))

average_grade_rbh = (grade1_rbh + grade2_rbh + grade3_rbh) / 3

if average_grade_rbh >= 90:
    remark_rbh = "Excellent"
elif average_grade_rbh >= 85:
    remark_rbh = "Very Good"
elif average_grade_rbh >= 80:
    remark_rbh = "Good"
elif average_grade_rbh >= 75:
    remark_rbh = "Fair"
else:
    remark_rbh = "Failed"

print("\n----- STUDENT GRADE ANALYZER -----")
print("Student Name:", student_name_rbh)
print("Average Grade:", round(average_grade_rbh, 2))
print("Remark:", remark_rbh)
