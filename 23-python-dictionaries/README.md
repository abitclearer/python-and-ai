# Episode 23 · Python Dictionaries

*Look It Up by Name*

A dictionary stores key-value pairs, so you look things up by name instead of by position. Make one, add, change, remove and look up pairs, loop over them, then build a menu-driven shopping cart.

**Notes:** [23-python-dictionaries.pdf](23-python-dictionaries.pdf) (colour PDF, A4)

## Key points

- A dictionary stores **key-value pairs**. Every **key is unique**, and you can change it. There is **no index**: you look up by key.
- Keys must be things that **can't change** (strings, numbers, tuples). A list as a key is a **TypeError: unhashable type**.
- `d[key] = value` **adds or changes**: the key decides. `pop` hands back the value, `del` just removes it.
- `d[key]` raises a **KeyError** for a missing key; `d.get(key)` returns **None**.

## Code

| File | What it is |
|---|---|
| [`code/cart.py`](code/cart.py) | Program from the video |
| [`code/dict_ops.py`](code/dict_ops.py) | Program from the video |
| [`code/duplicate_key.py`](code/duplicate_key.py) | Program from the video |
| [`code/mistakes/list_key.py`](code/mistakes/list_key.py) | Mistake example, stops with an error on purpose: a list can change, so it can't be a dictionary key. |
| [`code/mistakes/missing_key.py`](code/mistakes/missing_key.py) | Mistake example, stops with an error on purpose: square brackets raise a KeyError when the key isn't there (get returns None). |
| [`code/scores.py`](code/scores.py) | Program from the video |

Each program ends with a `# Output:` comment showing what it prints. To run one, install Python 3 from python.org,
then run `python <file>.py` in a terminal (on macOS and Linux: `python3 <file>.py`).

Files in `code/mistakes/` are the mistakes shown in the video. They are meant to fail, so you can see the error for yourself.

---
Part of [Python and AI](../README.md) by A Bit Clearer.
