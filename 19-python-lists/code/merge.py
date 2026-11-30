list1 = [12, 54, 3, 123, 54]
list2 = [55, 80, 72, 123, 54]

# 1. merge the two lists (or: merged = [*list1, *list2])
merged = list1 + list2
print("Merged:", merged)

# 2. remove the duplicates
unique = []
for number in merged:
    if number not in unique:
        unique.append(number)
print("Unique:", unique)

# Output:
# Merged: [12, 54, 3, 123, 54, 55, 80, 72, 123, 54]
# Unique: [12, 54, 3, 123, 55, 80, 72]
