# Episode 21 · Python Tuples

*Packing and Unpacking*

A tuple is a list that can't be changed. Index it, slice it, count and find values, pack and unpack it (with a star for the leftovers), and use it to print a grade report.

**Notes:** [21-python-tuples.pdf](21-python-tuples.pdf) (colour PDF, A4)

## Key points

- A tuple can repeat values, is **ordered** and can be indexed and sliced, but it's **read only**. `scores[0] = 100` raises a **TypeError**.
- Only two methods: `count` (how many) and `index` (where; the first match, or a **ValueError**).
- **The comma makes the tuple**: `(100)` is an int, `(100,)` is a tuple.
- Packing puts values into a tuple; unpacking hands them to variables. A **starred name collects the rest into a list**, and `a, b = b, a` packs, then unpacks.

## Code

| File | What it is |
|---|---|
| [`code/grades.py`](code/grades.py) | Program from the video |
| [`code/grades_unpacked.py`](code/grades_unpacked.py) | Program from the video |
| [`code/mistakes/change_a_tuple.py`](code/mistakes/change_a_tuple.py) | Mistake example, stops with an error on purpose: tuples are immutable, so an element can't be replaced. |
| [`code/mistakes/index_not_found.py`](code/mistakes/index_not_found.py) | Mistake example, stops with an error on purpose: index() can't find a value that isn't in the tuple. |
| [`code/mistakes/unpack_count.py`](code/mistakes/unpack_count.py) | Mistake example, stops with an error on purpose: seven values can't be unpacked into six variables. |
| [`code/one_value.py`](code/one_value.py) | Program from the video |
| [`code/swap.py`](code/swap.py) | Program from the video |
| [`code/tuples.py`](code/tuples.py) | Program from the video |
| [`code/unpacking.py`](code/unpacking.py) | Program from the video |

Each program ends with a `# Output:` comment showing what it prints. To run one, install Python 3 from python.org,
then run `python <file>.py` in a terminal (on macOS and Linux: `python3 <file>.py`).

Files in `code/mistakes/` are the mistakes shown in the video. They are meant to fail, so you can see the error for yourself.

---
Part of [Python and AI](../README.md) by A Bit Clearer.
