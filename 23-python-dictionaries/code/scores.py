scores = {"Olivia": 92, "Liam": 78, "Sophia": 85, "Noah": 64}
print(scores)
print(type(scores))

keys = {1: "int", 1.5: "float", (1, 2): "tuple"}
print(keys)
# bad = {["a", "b"]: "list"}

print(scores["Sophia"])
scores["Sophia"] = 90
print(scores)

# Output:
# {'Olivia': 92, 'Liam': 78, 'Sophia': 85, 'Noah': 64}
# <class 'dict'>
# {1: 'int', 1.5: 'float', (1, 2): 'tuple'}
# 85
# {'Olivia': 92, 'Liam': 78, 'Sophia': 90, 'Noah': 64}
