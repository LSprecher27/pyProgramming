# Name: Luke Sprecher
# Date: 14 Dec 2026
# Program: Price list - ask price and print formatted list

def get_prices(count):
    prices = []
    for i in range(count):
        price = float(input(f"Price {i + 1}:"))
        prices.append(price)
        print(prices)
    return prices

def print_prices(prices):
    for i in range(len(prices)):
        print(f"Item {i + 1}: ${prices[i]:.2f}")

prices = get_prices(4)
print_prices(prices)
