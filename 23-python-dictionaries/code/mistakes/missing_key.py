# This program raises an error on purpose: square brackets raise a KeyError when the key isn't there (get returns None).
scores = {"Olivia": 92, "Liam": 78, "Sophia": 85, "Noah": 64}
print(scores["Zoe"])
