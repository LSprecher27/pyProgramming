# Name: Luke Sprecher
# Date: 14 Dec 2026
# Program: Sort race times both ways

times = [48, 52, 45, 50, 47]

print(f"Fastest first: {sorted(times)}")
print(f"Slowest first: {sorted(times, reverse=True)}")
print(f"Original:      {times}")
