"""Tests for the loop exercises in loops.py."""

from loops import (
    count_up_from_negative,
    get_whole_number,
    multiples_of_13,
    print_win,
    times_table,
)


def test_print_win(capsys):
    print_win()
    out = capsys.readouterr().out
    assert out.count("You win!") == 3
    assert "Congratulations" in out


def test_count_up_from_negative(capsys):
    count_up_from_negative()
    assert capsys.readouterr().out.split() == [str(number) for number in range(-10, 1)]


def test_times_table(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda prompt="": "3")
    times_table()
    out = capsys.readouterr().out
    assert "1 x 3 = 3" in out
    assert "12 x 3 = 36" in out


def test_multiples_of_13(monkeypatch, capsys):
    answers = iter(["1", "30"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))
    multiples_of_13()
    assert capsys.readouterr().out.split() == ["13", "26"]


def test_get_whole_number_asks_again(monkeypatch, capsys):
    answers = iter(["abc", "7"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))
    assert get_whole_number("? ") == 7
    assert "Please type a whole number." in capsys.readouterr().out
