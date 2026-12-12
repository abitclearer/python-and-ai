# This program raises an error on purpose: a list can change, so it can't be a dictionary key.
bad = {["a", "b"]: "list"}
print(bad)
