nums = (5, 7, 9, 1, 8, 3, 12)
nums2 = 5, 7, 9, 1, 8, 3, 12
print(nums)
print(nums2)

a, b, c, d, e, f, g = nums
print(a, b, c, d, e, f, g)

first, second, *middle, last = nums
print(first, second)
print(middle)
print(last)

*rest, second_last, last = nums
print(rest)
print(second_last, last)

# Output:
# (5, 7, 9, 1, 8, 3, 12)
# (5, 7, 9, 1, 8, 3, 12)
# 5 7 9 1 8 3 12
# 5 7
# [9, 1, 8, 3]
# 12
# [5, 7, 9, 1, 8]
# 3 12
