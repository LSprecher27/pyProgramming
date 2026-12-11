# Name: Luke Sprecher
# Date: December 11, 2026
# Program: Bigger of Two


def bigger(a, b):
    
    if a > b:
        return a
    else:
        return b


first = float(input("First number: "))
second = float(input("Second number: "))

result = bigger(first, second)
print(f"The bigger number is {result:g}")
