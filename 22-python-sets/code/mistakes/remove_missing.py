# This program raises an error on purpose: remove() raises a KeyError when the element isn't in the set.
s1 = {100, 300, 400, 500, 600, 700, 800, 1200}
s1.remove(999)
