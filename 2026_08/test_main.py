from main import first, second

def test_first():
    assert first("abcde", 60, 8) == "dceacbed"

def test_second():
    assert second("abcde", 60 + 100000000000000, 8) == "edebcaac"
