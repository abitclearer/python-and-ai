# the squares of 1 to 20: a loop and append
squares = []
for i in range(1, 21):
    squares.append(i ** 2)
print(squares)

# the same list, with a list comprehension
squares2 = [i ** 2 for i in range(1, 21)]
print(squares2)

# only the even numbers, squared
numbers = [12, 45, 77, 80, 92, 33, 57, 97, 98, 32, 122]
new_list = [i ** 2 for i in numbers if i % 2 == 0]
print(new_list)

# Output:
# [1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225, 256, 289, 324, 361, 400]
# [1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225, 256, 289, 324, 361, 400]
# [144, 6400, 8464, 9604, 1024, 14884]
