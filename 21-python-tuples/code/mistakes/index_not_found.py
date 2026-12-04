# This file raises an error on purpose: index() can't find a value that isn't in the tuple.
# ValueError: tuple.index(x): x not in tuple
scores = (80, 95, 78, 50, 80, 85, 20)
print(scores.index(99))
