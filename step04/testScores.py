avg = 0

for ask in range (5):
    testScore = int(input("Give me a test score: "))
    print(f"Test Score: {testScore}")
    avg = testScore + avg

avg = round(avg / 5, 1)
print(f"Average: {avg}")
