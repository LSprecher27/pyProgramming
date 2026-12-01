# Name: Luke Sprecher
# Date: 12/01/26
# Program: Calculates ticket price. Under 12 Pats $5, 65 and older pays $6, and everyone else pays $10

age = int(input("What is your age?"))
OLD = 6
YOUNG = 5

TK_PRICE = 10

total = 0

if age <= 11:
    total = YOUNG
elif age >= 65:
    total = OLD
else:
    total = TK_PRICE

print(f"Ticket price: ${total}")
