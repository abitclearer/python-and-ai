# Episode 18 · Python break and continue

*Leave the Loop, or Skip Ahead*

Use while True with break to build a login loop, skip the rest of a round with continue, and build a number guessing game with random.randint.

**Notes:** [18-python-break-and-continue.pdf](18-python-break-and-continue.pdf) (colour PDF, A4)

## Key points

- **break** ends the **whole loop** straight away; the program carries on after the loop. If a loop ends with break, its **else** block doesn't run.
- **continue** ends only the **current round** and jumps back to the top of the loop for the next one.
- Both only work **inside a loop** (while or for). `while True` plus a `break` is the pattern for "you don't know how many rounds, but you know when to stop".
- `random.randint(1, 100)` picks a whole number from 1 to 100, **both ends included** (unlike `range`).

## Code

| File | What it is |
|---|---|
| [`code/guess.py`](code/guess.py) | Program from the video |
| [`code/login.py`](code/login.py) | Program from the video |

Each program ends with a `# Output:` comment showing what it prints. To run one, install Python 3 from python.org,
then run `python <file>.py` in a terminal (on macOS and Linux: `python3 <file>.py`).

---
Part of [Python and AI](../README.md) by A Bit Clearer.
