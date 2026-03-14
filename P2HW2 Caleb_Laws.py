#Caleb Laws
#3/13/2026
#P2HW2 - Grades Program
#This program will take a set of grade percentages and calculate the average, highest, and lowest grade.

#Creating a Template list to hold the grades
module_grades= []

#Obtain Grade inputs
grade1 = float(input("Enter grade for module 1: "))
module_grades.append(grade1)
grade2 = float(input("Enter grade for module 2: "))
module_grades.append(grade2)    
grade3 = float(input("Enter grade for module 3: "))
module_grades.append(grade3)
grade4 = float(input("Enter grade for module 4: "))
module_grades.append(grade4)
grade5 = float(input("Enter grade for module 5: "))
module_grades.append(grade5)
grade6 = float(input("Enter grade for module 6: "))
module_grades.append(grade6)

#Show the Results and Output the Average, Highest,Sum of Grades, and Lowest Grade
print("---------Results---------")
print(f"Lowest Grade: {min(module_grades)}")
print(f"Highest Grade: {max(module_grades)}")
print(f"Average Grade: {sum(module_grades)/len(module_grades):.2f}")
print(f"Sum of Grades: {sum(module_grades)}")
print("-------------------------")
