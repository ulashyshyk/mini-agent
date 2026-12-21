"""Tests for playground.stats."""

import pytest

from playground.stats import average, maximum


def test_average_normal_case():
    assert average([2, 4, 6]) == 4.0


def test_average_empty_list():
    assert average([]) == 0


def test_average_single_item():
    assert average([5]) == 5.0


def test_average_negative_numbers():
    assert average([-2, -4, -6]) == -4.0


def test_maximum_normal_case():
    assert maximum([3, 1, 4, 1, 5, 9]) == 9


def test_maximum_empty_list():
    assert maximum([]) is None


def test_maximum_single_item():
    assert maximum([42]) == 42


def test_maximum_negative_numbers():
    assert maximum([-10, -3, -5]) == -3
