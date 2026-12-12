scores = {"Olivia": 92, "Liam": 78, "Sophia": 85, "Noah": 64}
print(scores)

scores["Ethan"] = 70
print(scores)
scores["Ethan"] = 88
print(scores)

print(scores["Ethan"])
print(scores.get("Ethan"))
print(scores.get("Zoe"))
# print(scores["Zoe"])

print(scores.keys())
print(scores.values())
print(scores.items())

removed = scores.pop("Noah")
print(removed)
del scores["Liam"]
print(scores)

for key in scores.keys():
    print(f"{key}: {scores[key]}")

for item in scores.items():
    print(f"{item[0]}: {item[1]}")

for name, score in scores.items():
    print(f"{name}: {score}")

# Output:
# {'Olivia': 92, 'Liam': 78, 'Sophia': 85, 'Noah': 64}
# {'Olivia': 92, 'Liam': 78, 'Sophia': 85, 'Noah': 64, 'Ethan': 70}
# {'Olivia': 92, 'Liam': 78, 'Sophia': 85, 'Noah': 64, 'Ethan': 88}
# 88
# 88
# None
# dict_keys(['Olivia', 'Liam', 'Sophia', 'Noah', 'Ethan'])
# dict_values([92, 78, 85, 64, 88])
# dict_items([('Olivia', 92), ('Liam', 78), ('Sophia', 85), ('Noah', 64), ('Ethan', 88)])
# 64
# {'Olivia': 92, 'Sophia': 85, 'Ethan': 88}
# Olivia: 92
# Sophia: 85
# Ethan: 88
# Olivia: 92
# Sophia: 85
# Ethan: 88
# Olivia: 92
# Sophia: 85
# Ethan: 88
