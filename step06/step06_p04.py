# Name: Luke Sprecher
# Date: 14 Dec 2026
# Program: Print a numbered snack menu

snacks = ["Chips", "Pretzels", "Popcorn", "Trail mix"]

print("--- Snack Menu ---")
for i in range(len(snacks)):
    print(f"{i + 1}. {snacks[i]}")
