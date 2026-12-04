scores = (80, 95, 78, 50, 80, 85, 20)
print(scores)
print(type(scores))

print(scores[0])
print(scores[-1])

# scores[0] = 100
print(scores[0:5])

print(scores.count(80))
print(scores.index(80))

# Output:
# (80, 95, 78, 50, 80, 85, 20)
# <class 'tuple'>
# 80
# 20
# (80, 95, 78, 50, 80)
# 2
# 0
