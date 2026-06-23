# Python Game of Life Template

A beginner-friendly Python template for **Conway's Game of Life**.

This repository already includes:
- a clear terminal grid display,
- helper functions for grid creation and neighbor counting,
- a runnable `main.py`,
- and tests for the provided technical scaffolding.

You only need to fill in the game logic in one place.

## Getting started

1. Make sure Python 3.10+ is installed.
2. Run the tests:

```bash
python -m unittest discover -v
```

3. Run the app:

```bash
python main.py
```

You will see a message asking you to implement `next_cell_state`.

## Where beginners should code

Open this file:

- `game_of_life/core.py`

Implement this function:

- `next_cell_state(current_state: int, live_neighbors: int) -> int`

It contains Conway's rules reminder in the docstring.

## Project structure

- `main.py` → runs the simulation loop and prints generations
- `game_of_life/core.py` → helper utilities + the logic TODO to fill
- `tests/test_core.py` → focused tests for the provided template behavior

## Suggested beginner workflow

1. Implement `next_cell_state`.
2. Re-run tests (`python -m unittest discover -v`).
3. Run `python main.py` and observe how patterns evolve.
