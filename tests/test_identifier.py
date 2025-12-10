from identifier import is_valid_identifier

def test_empty():
    assert not is_valid_identifier("")

def test_one_letter():
    assert is_valid_identifier("a")

def test_max_length():
    assert is_valid_identifier("abc123")

def test_too_long():
    assert not is_valid_identifier("abc1234")

def test_starts_with_digit():
    assert not is_valid_identifier("1abc")

def test_starts_with_symbol():
    assert not is_valid_identifier("_abc")

def test_contains_symbol():
    assert not is_valid_identifier("ab$c")

def test_only_letters():
    assert is_valid_identifier("abc")

def test_only_digits_after_letter():
    assert is_valid_identifier("a123")
