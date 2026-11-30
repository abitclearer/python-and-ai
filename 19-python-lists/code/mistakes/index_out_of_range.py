# This file raises an error on purpose: index 10 doesn't exist in an 8-element list.
# IndexError: list assignment index out of range
data = [56, 90, 88, 65, 90, "cat", "hello", True]
data[10] = "bird"
