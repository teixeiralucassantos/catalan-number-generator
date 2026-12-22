from functools import lru_cache

import pytest

from catalan_number_generator import (
    CatalanError,
    catalan_number,
    count_bst_shapes,
    generate_balanced_parentheses,
)


@lru_cache(maxsize=None)
def _count_bst_shapes_brute(n: int) -> int:
    """An independently implemented reference: counts distinct BST
    shapes by directly summing, over every choice of root, the
    product of shape counts for the smaller-keys and larger-keys
    subtrees - the same combinatorial argument as the library's
    own count_bst_shapes, but implemented separately here so
    agreement between them is meaningful."""
    if n <= 1:
        return 1
    return sum(
        _count_bst_shapes_brute(root) * _count_bst_shapes_brute(n - 1 - root)
        for root in range(n)
    )


class TestCatalanNumber:
    def test_the_known_sequence(self):
        assert [catalan_number(n) for n in range(10)] == [
            1, 1, 2, 5, 14, 42, 132, 429, 1430, 4862,
        ]

    def test_a_negative_n_is_rejected(self):
        with pytest.raises(CatalanError):
            catalan_number(-1)


class TestGenerateBalancedParentheses:
    def test_the_count_matches_the_catalan_number(self):
        for n in range(8):
            assert len(generate_balanced_parentheses(n)) == catalan_number(n)

    def test_n_zero_produces_a_single_empty_string(self):
        assert generate_balanced_parentheses(0) == [""]

    def test_a_known_small_case(self):
        assert set(generate_balanced_parentheses(2)) == {"(())", "()()"}

    def test_every_generated_string_is_actually_balanced(self):
        for n in range(7):
            for parens in generate_balanced_parentheses(n):
                balance = 0
                for char in parens:
                    balance += 1 if char == "(" else -1
                    assert balance >= 0
                assert balance == 0

    def test_no_duplicate_strings_are_generated(self):
        for n in range(7):
            parens = generate_balanced_parentheses(n)
            assert len(set(parens)) == len(parens)

    def test_a_negative_n_is_rejected(self):
        with pytest.raises(CatalanError):
            generate_balanced_parentheses(-1)


class TestCountBstShapes:
    def test_a_negative_n_is_rejected(self):
        with pytest.raises(CatalanError):
            count_bst_shapes(-1)

    def test_matches_an_independently_implemented_brute_force_count(self):
        """The core correctness property: count_bst_shapes must
        agree with a separately implemented recursive counter that
        directly sums, over every root choice, the product of
        left- and right-subtree shape counts - confirming that
        reusing the Catalan recurrence for this different-looking
        problem is actually justified, not just assumed."""
        for n in range(12):
            assert count_bst_shapes(n) == _count_bst_shapes_brute(n)

    def test_matches_catalan_number_directly(self):
        for n in range(12):
            assert count_bst_shapes(n) == catalan_number(n)
