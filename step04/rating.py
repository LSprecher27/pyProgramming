rtg = int(input("Rate the movie (1-10):"))

while rtg < 1 or rtg > 10:
    print("Please enter only numbers 1-10")
    rtg = int(input("Rate the movie (1-10):"))

print(f"Your Rating: {rtg}")
