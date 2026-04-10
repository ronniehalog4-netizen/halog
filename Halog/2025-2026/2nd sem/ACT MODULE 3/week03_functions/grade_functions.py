def calculate_average_rbh(grades):
    return sum(grades) / len(grades)


def get_remark_rbh(averagegrade_rbh):
    if averagegrade_rbh >= 90:
        return "Excellent"
    elif averagegrade_rbh >= 85:
        return "Very Good"
    elif averagegrade_rbh >= 80:
        return "Good"
    elif averagegrade_rbh >= 75:
        return "Fair"
    else:
        return "Failed"


grade1_rbh = float(input("Enter grade for Subject 1: "))
grade2_rbh = float(input("Enter grade for Subject 2: "))
grade3_rbh = float(input("Enter grade for Subject 3: "))

average_grade_rbh = calculate_average_rbh([grade1_rbh, grade2_rbh, grade3_rbh])
remark_rbh = get_remark_rbh(average_grade_rbh)

print("\n----- GRADE PROCESSOR -----")
print("Average Grade:", round(average_grade_rbh, 2))
print("Remark:", remark_rbh)
