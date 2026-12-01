
# Student Marks Calculator

mark1 = float(input("Enter mark for Subject 1: "))
mark2 = float(input("Enter mark for Subject 2: "))
mark3 = float(input("Enter mark for Subject 3: "))

total = mark1 + mark2 + mark3
average = total / 3

if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
else:
    grade = "C"

print("\nTotal Marks:", total)
print("Average Marks:", average)
print("Grade:", grade)
