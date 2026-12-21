"""Tests for <module>. Copy this file to tests/test_<module>.py and fill it in."""

import pytest

from <package>.<module> import <function>


def test_<function>_normal_case():
    assert <function>(<typical input>) == <expected>


def test_<function>_edge_case():
    assert <function>(<edge input>) == <expected>


def test_<function>_invalid_input_raises():
    with pytest.raises(<ExpectedError>):
        <function>(<bad input>)
