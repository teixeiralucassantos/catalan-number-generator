# catalan-number-generator

Catalan numbers, built entirely from scratch, along with two
classic combinatorial problems they count: the number of ways to
balance n pairs of parentheses, and the number of distinct-shaped
binary search trees with n nodes. The same recurrence, and the
same sequence of numbers, governs both.

## Decisions worth knowing

- **The core recurrence is `C(0) = 1`, `C(n) = sum of C(i) * C(n-1-i)`
  for i from 0 to n-1.** It comes directly from counting balanced
  parenthesizations: fixing the first pair as `(...)...`, the part
  immediately inside it can be any balanced arrangement of `i`
  pairs, and whatever follows must be a balanced arrangement of the
  remaining `n-1-i` pairs - summing over every split point `i`
  counts every arrangement exactly once.
- **`count_bst_shapes` reuses the exact same recurrence**, since
  choosing which of n keys sits at the root leaves the smaller keys
  as a left subtree and the larger keys as a right subtree, and the
  number of shapes for `i` and `n-1-i` keys combined is their
  product - summed over every root choice. This is tested against
  an *independently implemented* brute-force BST-shape counter
  (not one that just restates the same recurrence) to confirm the
  reuse is actually justified by the combinatorics, not merely
  assumed because the numbers happen to look similar.
- **Balanced-parentheses generation uses backtracking**, not the
  closed-form count: an opening paren can be added while fewer than
  n have been used, and a closing paren can be added while doing so
  wouldn't leave more closes than opens - this naturally produces
  every valid string with no duplicates and no invalid ones, which
  the test suite verifies directly rather than trusting by
  construction.

## Usage

```python
from catalan_number_generator import (
    catalan_number,
    generate_balanced_parentheses,
    count_bst_shapes,
)

catalan_number(4)                    # 14
generate_balanced_parentheses(2)     # ["(())", "()()"]
count_bst_shapes(3)                  # 5
```

## Tests

`pytest` (11 tests) plus an end-to-end demo: generating all 14
balanced parenthesizations for n=4 (an autocomplete-style
scenario), the known first-10 Catalan numbers, `count_bst_shapes`
cross-checked for n=0 through 9 against an independently
implemented brute-force BST-shape counter, and degenerate/error
cases.

- `test_matches_an_independently_implemented_brute_force_count` is
  the most important check here - it exists specifically to verify
  that reusing the Catalan recurrence for the BST-counting problem
  is mathematically justified, rather than just assuming two
  similar-looking sequences of numbers must be the same thing.
- `test_every_generated_string_is_actually_balanced` and
  `test_no_duplicate_strings_are_generated` confirm the backtracking
  generator's output directly, rather than trusting its count alone.

## Known limitations

- `catalan_number` grows the DP table from scratch on every call
  (O(n) time and space, no memoization across calls); for repeated
  calls with different `n`, recomputing shared prefixes is wasted
  work, though still fast for any practically sized `n`.
- `generate_balanced_parentheses` returns every arrangement
  explicitly, which is exponential in `n` (the count is the n-th
  Catalan number itself) - impractical for `n` much beyond the
  low tens.
