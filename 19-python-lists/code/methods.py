nums = [56, 90, 88, 65, 209, 72, 90, 100, 145]

nums.append(188)
print(nums)

nums.insert(2, 80)
print(nums)

nums.remove(90)
print(nums)

removed = nums.pop(1)
print(removed, nums)

last = nums.pop()
print(last, nums)

nums.sort()
print(nums)

nums.reverse()
print(nums)

# Output:
# [56, 90, 88, 65, 209, 72, 90, 100, 145, 188]
# [56, 90, 80, 88, 65, 209, 72, 90, 100, 145, 188]
# [56, 80, 88, 65, 209, 72, 90, 100, 145, 188]
# 80 [56, 88, 65, 209, 72, 90, 100, 145, 188]
# 188 [56, 88, 65, 209, 72, 90, 100, 145]
# [56, 65, 72, 88, 90, 100, 145, 209]
# [209, 145, 100, 90, 88, 72, 65, 56]
