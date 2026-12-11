# Name: Luke Sprecher
# Date: December 11, 2026
# Program: Even or Odd


def is_even(number):
    
    return number % 2 == 0


number = int(input("Enter a number: "))

if is_even(number):
    print(f"{number} is even.")
else:
    print(f"{number} is odd.")
