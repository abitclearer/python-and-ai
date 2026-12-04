# This file raises an error on purpose: seven values can't be unpacked into six variables.
# ValueError: too many values to unpack (expected 6)
nums = (5, 7, 9, 1, 8, 3, 12)
a, b, c, d, e, f = nums
print(a, b, c, d, e, f)
