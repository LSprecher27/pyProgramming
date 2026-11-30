name = input("Please enter your name:")
bar = ""
points = int(input("How many points did you score?"))

for count in range(points):
    bar = bar + "*"

print(f"{name}: {bar}")
