import io
import textwrap

import pytest

from main import first


def block(s: str) -> str:
    return textwrap.dedent(s).strip("\n") + "\n"


@pytest.mark.parametrize("input,print_time", [
    (
        '''
        ...#..
        ......
        F...F.
        L..7..
        ......
        ...#..
        ''',
        290521
    ),
    (
        '''
        F-7
        |#|
        L-J
        ''',
        50104
    ),
    (
        '''
        ..........
        .|.F..|...
        ..|....-..
        ...L.F-..J
        L...#...-.
        .....-...|
        ..7#L..|..
        |.........
        ..||..-.-.
        ..........
        ''',
        1853455
    ),
])
def test_first(input, print_time):
    assert first(io.StringIO(block(input))) == print_time
