a = 10
b = 20
a, b = b, a
print(a, b)

a = 100
b = 200
c = 300
c, a, b = a, b, c
print(a, b, c)

# Output:
# 20 10
# 200 300 100
