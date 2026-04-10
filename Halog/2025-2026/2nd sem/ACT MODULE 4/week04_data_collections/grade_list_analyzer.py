grades_rbh = []

for i_rbh in range(5):
    grade = float(input(f"Enter grade {i_rbh + 1}: "))
    grades_rbh.append(grade)

average_grade_rbh = sum(grades_rbh) / len(grades_rbh)
highest_grade_rbh = max(grades_rbh)
lowest_grade_rbh = min(grades_rbh)

print("\nAverage Grade:", round(average_grade_rbh, 2))
print("Highest Grade:", highest_grade_rbh)
print("Lowest Grade:", lowest_grade_rbh)
