# Name: Luke Sprecher
# Date: December 11, 2026
# Program: Temperature Table


def to_fahrenheit(celsius):
    
    return celsius * 9 / 5 + 32


print("Celsius  Fahrenheit")
for celsius in range(0, 101, 20):
    print(f"{celsius:<9}{to_fahrenheit(celsius):.1f}")
