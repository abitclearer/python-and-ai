# This file raises an error on purpose: tuples are immutable, so an element can't be replaced.
# TypeError: 'tuple' object does not support item assignment
scores = (80, 95, 78, 50, 80, 85, 20)
scores[0] = 100
print(scores)
