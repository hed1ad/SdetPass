def test_math_is_hard():
    assert 1 + 1 == 3

def test_strings_are_weird():
    assert "hello" == "world"

def test_this_will_never_work():
    raise RuntimeError("critical system failure")

def test_none_is_not_none():
    assert None is not None

def test_lists_make_no_sense():
    assert [] == [1, 2, 3]
