from pygame import check_number, ending


def test_guess_too_high():
    assert check_number(50, 30) == "Lower!"


def test_guess_too_low():
    assert check_number(10, 30) == "Higher!"


def test_correct_guess():
    assert check_number(30, 30) == ending


def test_boundaries():
    assert check_number(1, 100) == "Higher!"
    assert check_number(100, 1) == "Lower!"
    assert check_number(1, 1) == ending
    