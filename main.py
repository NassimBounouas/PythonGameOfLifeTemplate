"""Run a beginner-friendly Game of Life simulation from the terminal."""

from __future__ import annotations

import time

from game_of_life.core import compute_next_generation, create_empty_grid, format_grid, seed_glider


def run(steps: int = 10, delay_seconds: float = 0.25) -> None:
    """Run and display generations in the terminal."""
    grid = create_empty_grid(10, 10)
    seed_glider(grid)

    for generation in range(steps):
        print(f"Generation {generation}")
        print(format_grid(grid))
        print()

        try:
            grid = compute_next_generation(grid)
        except NotImplementedError as exc:
            print(exc)
            print("\nOpen game_of_life/core.py and implement next_cell_state to continue.")
            break

        time.sleep(delay_seconds)


if __name__ == "__main__":
    run()
