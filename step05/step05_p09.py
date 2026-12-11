# Name: Luke Sprecher
# Date: December 11, 2026
# Program: Rectangle Area and Perimeter


def calculate_area(width, height):
    
    return width * height


def calculate_perimeter(width, height):
    """
    Purpose: Calculate the perimeter of a rectangle.
    Parameters: width (float) - the rectangle width; height (float) - the rectangle height.
    Returns: float - the rectangle perimeter.
    """
    return 2 * (width + height)


width = float(input("Width: "))
height = float(input("Height: "))

print(f"Area:      {calculate_area(width, height)}")
print(f"Perimeter: {calculate_perimeter(width, height)}")
