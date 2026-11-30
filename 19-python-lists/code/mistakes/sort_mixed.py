# This file raises an error on purpose: sort() can't compare a number with a string.
# TypeError: '<' not supported between instances of 'str' and 'int'
mixed = [90, "hello", 56]
mixed.sort()
