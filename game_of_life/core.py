"""Core helpers for a beginner-focused Game of Life template."""

from __future__ import annotations

from typing import List

Grid = List[List[int]]


def create_empty_grid(rows: int, cols: int) -> Grid:
    """Create a rows x cols grid filled with dead cells (0)."""
    return [[0 for _ in range(cols)] for _ in range(rows)]


def seed_glider(grid: Grid, top: int = 1, left: int = 1) -> None:
    """Place a glider pattern in the grid to make startup more interesting."""
    glider = [(0, 1), (1, 2), (2, 0), (2, 1), (2, 2)]
    for row_offset, col_offset in glider:
        row = top + row_offset
        col = left + col_offset
        if 0 <= row < len(grid) and 0 <= col < len(grid[0]):
            grid[row][col] = 1


def count_live_neighbors(grid: Grid, row: int, col: int) -> int:
    """Count how many live neighbors surround a cell."""
    live_neighbors = 0
    rows = len(grid)
    cols = len(grid[0])

    for row_offset in (-1, 0, 1):
        for col_offset in (-1, 0, 1):
            if row_offset == 0 and col_offset == 0:
                continue

            check_row = row + row_offset
            check_col = col + col_offset
            if 0 <= check_row < rows and 0 <= check_col < cols:
                live_neighbors += grid[check_row][check_col]

    return live_neighbors


def next_cell_state(current_state: int, live_neighbors: int) -> int:
    """Apply Conway's rules for one cell.

    Rules reminder:
    - Any live cell with fewer than 2 live neighbors dies.
    - Any live cell with 2 or 3 live neighbors lives.
    - Any live cell with more than 3 live neighbors dies.
    - Any dead cell with exactly 3 live neighbors becomes alive.
    """
    if current_state == 1:
        if live_neighbors == 2 or live_neighbors == 3:
            return 1
        return 0

    if live_neighbors == 3:
        return 1
    return 0


def compute_next_generation(grid: Grid) -> Grid:
    """Compute the next generation by applying `next_cell_state` to every cell."""
    rows = len(grid)
    cols = len(grid[0])
    new_grid = create_empty_grid(rows, cols)

    for row in range(rows):
        for col in range(cols):
            neighbors = count_live_neighbors(grid, row, col)
            new_grid[row][col] = next_cell_state(grid[row][col], neighbors)

    return new_grid


def format_grid(grid: Grid, alive: str = "█", dead: str = "·") -> str:
    """Render the grid as a printable string."""
    lines = []
    for row in grid:
        line = " ".join(alive if cell else dead for cell in row)
        lines.append(line)
    return "\n".join(lines)
