import pytest

from rechner import addiere, dividiere


def test_addiere():
    assert addiere(2, 3) == 5


def test_dividiere():
    assert dividiere(10, 2) == 5


def test_dividiere_durch_null():
    with pytest.raises(ValueError):
        dividiere(1, 0)
