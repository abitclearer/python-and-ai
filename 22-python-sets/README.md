# Episode 22 · Python Sets

*No Duplicates Allowed*

A set keeps each value once and in no particular order. Make one, add and remove elements, and compare sets with union, intersection and difference, then use them to sort out a class's clubs.

**Notes:** [22-python-sets.pdf](22-python-sets.pdf) (colour PDF, A4)

## Key points

- A set has **no order**, **no duplicates**, and **can be changed**. No order means no index: `nums[0]` raises a **TypeError**.
- Curly braces make a set, but **`{}` is an empty dictionary**: an empty set is `set()`.
- `add`, `remove` (a **KeyError** if it's missing), `discard` (no error), `pop` (an arbitrary element), `clear`.
- `&` intersection, `|` union, `-` difference. **Difference is one-sided**, and the order a set prints in means nothing.

## Code

| File | What it is |
|---|---|
| [`code/clubs.py`](code/clubs.py) | Program from the video |
| [`code/methods.py`](code/methods.py) | Program from the video |
| [`code/mistakes/remove_missing.py`](code/mistakes/remove_missing.py) | Mistake example, stops with an error on purpose: remove() raises a KeyError when the element isn't in the set. |
| [`code/mistakes/set_index.py`](code/mistakes/set_index.py) | Mistake example, stops with an error on purpose: a set has no order, so it has no index. |
| [`code/set_math.py`](code/set_math.py) | Program from the video |
| [`code/sets.py`](code/sets.py) | Program from the video |

Each program ends with a `# Output:` comment showing what it prints. To run one, install Python 3 from python.org,
then run `python <file>.py` in a terminal (on macOS and Linux: `python3 <file>.py`).

Files in `code/mistakes/` are the mistakes shown in the video. They are meant to fail, so you can see the error for yourself.

---
Part of [Python and AI](../README.md) by A Bit Clearer.
