# 1. make an empty list
numbers = []

# 2. fill it with ten numbers from the user
for i in range(10):
    number = int(input("Enter a number: "))
    numbers.append(number)
print("Numbers:", numbers)

# 3. sort it
numbers.sort()
print("Sorted:", numbers)

# 4. smallest, biggest, average
print("Min:", numbers[0])
print("Max:", numbers[-1])
print("Average:", sum(numbers) / len(numbers))

# Output (input: 56 | 45 | 76 | 23 | 43 | 65 | 109 | 18 | 200 | 65):
# Enter a number: 56
# Enter a number: 45
# Enter a number: 76
# Enter a number: 23
# Enter a number: 43
# Enter a number: 65
# Enter a number: 109
# Enter a number: 18
# Enter a number: 200
# Enter a number: 65
# Numbers: [56, 45, 76, 23, 43, 65, 109, 18, 200, 65]
# Sorted: [18, 23, 43, 45, 56, 65, 65, 76, 109, 200]
# Min: 18
# Max: 200
# Average: 70.0
