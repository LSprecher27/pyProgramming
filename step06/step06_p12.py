# Name: Luke Sprecher
# Date: 14 Dec 2026
# Program: Average lists with a function



def average(numbers):
    total = 0
    for number in numbers:
        total = total + number
    return total / len(numbers)

quiz_average = average([8, 9, 8, 9])
test_average = average([80, 90, 85])

print(f"Quiz average: {quiz_average:.1f}")
print(f"Test average: {test_average:.1f}")
