"""Catalan numbers and their combinatorial applications, built from scratch."""

from .catalan import (
    CatalanError,
    catalan_number,
    count_bst_shapes,
    generate_balanced_parentheses,
)

__version__ = "0.1.0"

__all__ = [
    "CatalanError",
    "catalan_number",
    "generate_balanced_parentheses",
    "count_bst_shapes",
]
