letters = ["a", "c", "h", "k", "l", "b", "x", "y", "z", "w"]

# [start:end:step], the end is not included
print(letters[0:5:1])
print(type(letters[0:5:1]))
print(letters[:5:1])
print(letters[:5:])
print(letters[:5])
print(letters[5])
print(letters[0:5:2])
print(letters[0:-3])

# Output:
# ['a', 'c', 'h', 'k', 'l']
# <class 'list'>
# ['a', 'c', 'h', 'k', 'l']
# ['a', 'c', 'h', 'k', 'l']
# ['a', 'c', 'h', 'k', 'l']
# b
# ['a', 'h', 'l']
# ['a', 'c', 'h', 'k', 'l', 'b', 'x']
