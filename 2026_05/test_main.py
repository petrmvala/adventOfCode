from main import first


def test_first():
    with open("test.txt", "r") as f:
        input = f.readline().strip()
        assert first(input) == 4268
