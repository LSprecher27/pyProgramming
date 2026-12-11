# Name: Luke Sprecher
# Date: December 11, 2026
# Program: Tip Calculator


def calculate_tip(bill, percent):
   
    return bill * percent / 100


bill = float(input("Bill amount: "))
percent = int(input("Tip percent: "))

# Processing
tip = calculate_tip(bill, percent)
total = bill + tip

print(f"Tip:   ${tip:.2f}")
print(f"Total: ${total:.2f}")
