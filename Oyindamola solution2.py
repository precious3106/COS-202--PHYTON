print("====================================")
print(" PERSONAL POCKET CGPA CALCULATOR(PPC)")
print("====================================")

total_grade_points = 0
total_course_units = 0

courses = int(input("Enter the number of courses: "))

for i in range(1, courses + 1):
    print("\nCourse", i)

    score = float(input("Enter your score (0 - 100): "))
    course_unit = int(input("Enter course unit: "))
    if score >= 70:
        grade = "A"
        point = 5
    elif score >= 60:
        grade = "B"
        point = 4
    elif score >= 50:
        grade = "C"
        point = 3
    elif score >= 45:
        grade = "D"
        point = 2
    elif score >= 40:
        grade = "E"
        point = 1
    else:
        grade = "F"
        point = 0

    print("Grade=", grade)
    print("Grade Point=", point)

    total_grade_points += point * course_unit
    total_course_units += course_unit

cgpa = total_grade_points / total_course_units

print("==============================")
print("TOTAL COURSE UNITS:", total_course_units)
print("TOTAL GRADE POINTS:", total_grade_points)
print("YOUR CGPA IS:", round(cgpa, 2))
if cgpa >= 4.50:
    print("Class of Degree: First Class")
elif cgpa >= 3.50:
    print("Class of Degree: Second Class Upper")
elif cgpa >= 2.40:
    print("Class of Degree: Second Class Lower")
elif cgpa >= 1.50:
    print("Class of Degree: Third Class")
else:
    print("Class of Degree: Pass")
print("==============================")