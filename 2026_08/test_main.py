from main import first

def test_first():
    with open("test.txt", "r") as f:
        assert first(f.readlines()) == "dceacbed"
