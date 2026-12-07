from main import first, second


def test_first():
    with open("test.txt", "r") as f:
        input = f.readline().strip()
        assert first(input) == 4268

def test_second():
    with open("test.txt", "r") as f:
        input = f.readline().strip()
        assert second(input) == 35332647
