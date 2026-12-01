text = "hello-world-of-python"

print(text.find("-"))
print(text.find("z"))
print(text.count("o"))

up = text.upper()
low = text.lower()
print(up)
print(low)

print(text.split("-"))
print(text.replace("-", "_"))
print(text.startswith("hello"))
print(text.endswith("java"))

padded = "   hello   "
print(padded.strip())
print("***sale***".strip("*"))

print(text)

# Output:
# 5
# -1
# 4
# HELLO-WORLD-OF-PYTHON
# hello-world-of-python
# ['hello', 'world', 'of', 'python']
# hello_world_of_python
# True
# False
# hello
# sale
# hello-world-of-python
