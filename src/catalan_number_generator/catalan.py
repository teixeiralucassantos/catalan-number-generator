"""Catalan numbers, built from scratch, along with two classic
combinatorial problems they count: the number of ways to balance
n pairs of parentheses, and the number of distinct-shaped binary
search trees with n nodes. The same recurrence (and the same
sequence of numbers) governs both - which is itself the point of
Catalan numbers being interesting: many seemingly unrelated
counting problems turn out to share this one underlying structure."""

from __future__ import annotations

__all__ = [
    "CatalanError",
    "catalan_number",
    "generate_balanced_parentheses",
    "count_bst_shapes",
]


class CatalanError(ValueError):
    pass


def catalan_number(n: int) -> int:
    """The n-th Catalan number, computed via the recurrence
    C(0) = 1, C(n) = sum over i from 0 to n-1 of C(i) * C(n-1-i).

    This recurrence comes directly from counting balanced
    parenthesizations: for n pairs, fixing the first pair as
    "(...)...", the "..." immediately inside it can be any balanced
    arrangement of i pairs (for some i from 0 to n-1), and whatever
    follows it must be a balanced arrangement of the remaining
    n-1-i pairs - summing C(i) * C(n-1-i) over every possible split
    point i counts every balanced arrangement exactly once.
    """
    if n < 0:
        raise CatalanError("n must be non-negative")

    catalan = [0] * (n + 1)
    catalan[0] = 1
    for k in range(1, n + 1):
        catalan[k] = sum(catalan[i] * catalan[k - 1 - i] for i in range(k))

    return catalan[n]


def generate_balanced_parentheses(n: int) -> list[str]:
    """Every distinct string of `n` balanced pairs of parentheses,
    generated via backtracking: at each step, an opening paren can
    be added as long as fewer than n have been used so far, and a
    closing paren can be added as long as doing so wouldn't leave
    more closing than opening parens at any point. The count of
    results this produces is always exactly `catalan_number(n)`."""
    if n < 0:
        raise CatalanError("n must be non-negative")

    results: list[str] = []

    def backtrack(current: list[str], open_count: int, close_count: int) -> None:
        if open_count == n and close_count == n:
            results.append("".join(current))
            return
        if open_count < n:
            current.append("(")
            backtrack(current, open_count + 1, close_count)
            current.pop()
        if close_count < open_count:
            current.append(")")
            backtrack(current, open_count, close_count + 1)
            current.pop()

    backtrack([], 0, 0)
    return results


def count_bst_shapes(n: int) -> int:
    """The number of structurally distinct binary search trees
    possible with `n` distinct keys, computed via the same
    recurrence as `catalan_number`: choosing which of the n keys
    sits at the root (there are n choices), the keys smaller than
    it form the left subtree and the keys larger form the right
    subtree, and the number of distinct shapes for i keys combined
    with n-1-i keys is the product of their individual shape
    counts - summing that product over every possible root choice
    is exactly the Catalan recurrence."""
    if n < 0:
        raise CatalanError("n must be non-negative")
    return catalan_number(n)
