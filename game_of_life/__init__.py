"""Beginner-friendly Game of Life template package."""

from .core import (
    Grid,
    compute_next_generation,
    count_live_neighbors,
    create_empty_grid,
    format_grid,
    seed_glider,
)

__all__ = [
    "Grid",
    "compute_next_generation",
    "count_live_neighbors",
    "create_empty_grid",
    "format_grid",
    "seed_glider",
]
