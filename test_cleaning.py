from clean_data import clean_exit_year


# TEST: 2-digit year
def test_two_digit_year():
    assert clean_exit_year("48") == 1948


# TEST: remove clutter (AD ASTR)
def test_remove_clutter():
    assert clean_exit_year("48 AD ASTR") == 1948


# TEST: remove 'S'
def test_remove_S():
    assert clean_exit_year("78S") == 1978


# TEST: normal 4-digit year
def test_four_digit():
    assert clean_exit_year("1961") == 1961


# TEST: empty input
def test_empty():
    assert clean_exit_year("") is None
