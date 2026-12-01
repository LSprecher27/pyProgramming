# Name: Luke Sprecher
# Date: 12/01/26
# Program: Determines wether a user is tall enough to ride a roller coaster.

height = int(input("Height (in inches)"))
age = int(input("Age:"))

if age >= 10 and height >= 48:
    print("You can ride!")
else:
    print("Sorry, you cannot ride.")
