# Episode 20 · Python Strings

*Index, Slice, Methods*

A string is a container of characters. Reach them by index, cut slices (and walk backwards with a negative step), use the everyday string methods, and put it together in a simple email check and a one-line palindrome test.

**Notes:** [20-python-strings.pdf](20-python-strings.pdf) (colour PDF, A4)

## Key points

- A string is **immutable** (you can't change it), **ordered** (every character has an index) and **iterable** (a for loop walks through it).
- Indexes start at **0** from the front and **-1** from the back. `text[4] = "x"` raises a **TypeError**.
- A slice is `text[start:end:step]`. The **end is never included**; a **negative step** walks backwards, and `text[::-1]` reverses the whole string.
- String methods never change the string: they **hand you a new value**. `count` tells you how many, `in` tells you whether it's there.

## Code

| File | What it is |
|---|---|
| [`code/email_check.py`](code/email_check.py) | Program from the video |
| [`code/email_check_in.py`](code/email_check_in.py) | Program from the video |
| [`code/mistakes/change_a_character.py`](code/mistakes/change_a_character.py) | Mistake example, stops with an error on purpose: strings are immutable, so a character can't be replaced. |
| [`code/palindrome.py`](code/palindrome.py) | Program from the video |
| [`code/string_methods.py`](code/string_methods.py) | Program from the video |
| [`code/string_slicing.py`](code/string_slicing.py) | Program from the video |
| [`code/strings.py`](code/strings.py) | Program from the video |

Each program ends with a `# Output:` comment showing what it prints. To run one, install Python 3 from python.org,
then run `python <file>.py` in a terminal (on macOS and Linux: `python3 <file>.py`).

Files in `code/mistakes/` are the mistakes shown in the video. They are meant to fail, so you can see the error for yourself.

---
Part of [Python and AI](../README.md) by A Bit Clearer.
