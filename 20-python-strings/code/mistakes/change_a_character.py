# This file raises an error on purpose: strings are immutable, so a character can't be replaced.
# TypeError: 'str' object does not support item assignment
text = "hello-python"
print(text[4])
print(text[-8])

text[4] = "x"
print(text)
