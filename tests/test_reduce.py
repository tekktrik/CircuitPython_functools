# SPDX-FileCopyrightText: 2026 Ulysses-QC
#
# SPDX-License-Identifier: MIT

"""Tests for reduce."""

from operator import add, sub

import pytest

from circuitpython_functools import reduce


def test_reduce_left_to_right():
    """Consume a single-pass iterator in order."""
    assert reduce(sub, iter([10, 3, 2])) == 5  # noqa: PLR2004
    assert reduce(sub, iter([3, 2]), 10) == 5  # noqa: PLR2004


def test_reduce_explicit_initial():
    """Treat an explicit None as a value, even with no items."""
    assert reduce(add, [], initial=None) is None
    assert reduce(lambda a, b: (a, b), [1], None) == (None, 1)


def test_reduce_single_item():
    """Return the only item without calling the function."""
    item = object()
    assert reduce(add, [item]) is item


def test_reduce_empty():
    """Require an initial value when there are no items."""
    with pytest.raises(TypeError):
        reduce(add, [])
