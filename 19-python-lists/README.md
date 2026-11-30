# Episode 19 · Python Lists

*Index, Slice, Methods, Comprehensions*

Store many values in one list, reach them by index from the front or the back, cut slices, use the six everyday list methods, and build new lists in one line with list comprehensions.

**Notes:** [19-python-lists.pdf](19-python-lists.pdf) (colour PDF, A4)

## Key points

- A **list** is written in square brackets with commas. It is **ordered**, it can **repeat** values, and you can **change** it.
- Every element has two indexes: from the front starting at **0**, and from the back starting at **-1**. An index that doesn't exist raises an **IndexError**.
- A slice is `list[start:end:step]`. The **end is never included**; leave out start, end or step and you get 0, the end of the list, and 1.
- `[i ** 2 for i in numbers if i % 2 == 0]` is a for loop, an `if` and an `append`, folded into one line.

## Code

| File | What it is |
|---|---|
| [`code/lists.py`](code/lists.py) | Program from the video |
| [`code/merge.py`](code/merge.py) | Program from the video |
| [`code/methods.py`](code/methods.py) | Program from the video |
| [`code/mistakes/index_out_of_range.py`](code/mistakes/index_out_of_range.py) | Mistake example, stops with an error on purpose: index 10 doesn't exist in an 8-element list. |
| [`code/mistakes/sort_mixed.py`](code/mistakes/sort_mixed.py) | Mistake example, stops with an error on purpose: sort() can't compare a number with a string. |
| [`code/slicing.py`](code/slicing.py) | Program from the video |
| [`code/squares.py`](code/squares.py) | Program from the video |
| [`code/stats.py`](code/stats.py) | Program from the video |

Each program ends with a `# Output:` comment showing what it prints. To run one, install Python 3 from python.org,
then run `python <file>.py` in a terminal (on macOS and Linux: `python3 <file>.py`).

Files in `code/mistakes/` are the mistakes shown in the video. They are meant to fail, so you can see the error for yourself.

---
Part of [Python and AI](../README.md) by A Bit Clearer.
