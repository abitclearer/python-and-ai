# A set of strings can print in a different order each run: the video shows one real run.
s2 = {"a", "b", "c", "d", "e", "x", "y"}
s3 = {"c", "e", "y", "z"}

print(s2.difference(s3))
print(s3.difference(s2))

print(s2.union(s3))
print(s3.union(s2))

print(s2.intersection(s3))
print(s3.intersection(s2))

print(s2 - s3)
print(s2 | s3)
print(s2 & s3)

# Output:
# {'d', 'x', 'b', 'a'}
# {'z'}
# {'d', 'y', 'x', 'z', 'b', 'c', 'a', 'e'}
# {'d', 'y', 'x', 'z', 'b', 'c', 'a', 'e'}
# {'y', 'e', 'c'}
# {'y', 'e', 'c'}
# {'d', 'x', 'b', 'a'}
# {'d', 'y', 'x', 'z', 'b', 'c', 'a', 'e'}
# {'y', 'e', 'c'}
