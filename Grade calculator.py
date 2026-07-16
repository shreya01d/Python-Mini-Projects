#grade calculator
#90-100 = A
#80-89 = B          
#70-79 = C
#60-69 = D
#0-59 = F
#calculating the grades on the basis of marks 
def calculate_grade(marks):
    total_marks = sum(marks)
    average_marks = total_marks / len(marks)

    if average_marks >= 90:
        return 'A'
    elif average_marks >= 80:
        return 'B'
    elif average_marks >= 70:
        return 'C'
    elif average_marks >= 60:
        return 'D'
    else:
        return 'F'

try:
    m1 = float(input("Enter marks for subject 1: "))
    m2 = float(input("Enter marks for subject 2: "))        
    m3 = float(input("Enter marks for subject 3: "))
    marks = [m1, m2, m3]
    while True:
        d = input("Do you want to enter marks for another subject? (y/n): ")
        if d.lower() == 'y':
            m4 = float(input("Enter marks for another subject : "))
            marks.append(m4)
            continue
        if d.lower() == 'n':
            break
except ValueError:
    print("Invalid input. Please enter numeric values for marks.")
grade = calculate_grade(marks)
print(f"The calculated grade is: {grade}")  