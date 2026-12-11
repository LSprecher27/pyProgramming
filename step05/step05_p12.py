# Name: Luke Sprecher
# Date: December 11, 2026
# Program: Use main


def calculate_total(price, quantity):
    
    return price * quantity


def main():
    """
    Purpose: Get order information and print the total cost.
    Parameters: None
    Returns: None
    """
    item = input("Item: ")
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))

    total = calculate_total(price, quantity)
    print(f"{quantity} {item} cost ${total:.2f}")


if __name__ == "__main__":
    main()
