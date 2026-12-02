import pytest

from main import first, second


@pytest.mark.parametrize("input,output", [
    ("roygbv", 11),
    ("vbgyor", 30),
    ("vvvvvv", 35),
])
def test_first(input, output):
    assert first(input) == output


@pytest.mark.parametrize("input,output", [
    ("rybryb", 32),
    ("vrvbvg", 33),
    ("groovyyoyo", 55),
    ("roygbvroygbvroygbv", 103),
])
def test_second(input, output):
    assert second(input) == output
