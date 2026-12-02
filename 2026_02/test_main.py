import pytest

from main import main


@pytest.mark.parametrize("input,output", [
    ("roygbv", 11),
    ("vbgyor", 30),
    ("vvvvvv", 35),
])
def test_main(input, output):
    assert main(input) == output
