data = [56, 90, 88, 65, 90, "cat", "hello", True]
print(type(data))

# read: index from the front starts at 0, from the back at -1
print(data[0])
print(data[-8])
print(data[2])
print(data[-6])

# change
data[5] = "dog"
print(data)

# delete
del data[6]
print(data)

# go through every element, in order
for item in data:
    print(item)

# Output:
# <class 'list'>
# 56
# 56
# 88
# 88
# [56, 90, 88, 65, 90, 'dog', 'hello', True]
# [56, 90, 88, 65, 90, 'dog', True]
# 56
# 90
# 88
# 65
# 90
# dog
# True
