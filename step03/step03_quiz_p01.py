# Name: Luke Sprecher
# Date: 12/01/26
# Program: This program asks for the amount of hours worked in a week, then determines if the hours are > 40 (overtime) else (no overtime)

hours = int(input("Hours Worked:"))

if hours > 40:
    print("Overtime.")
elif hours <= 40:
    print("No Overtime")

