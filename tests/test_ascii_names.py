"""Tests for the ASCII name printer."""

from ascii_names import ascii_codes, main


def test_ascii_codes():
    assert ascii_codes("Hi") == [72, 105]


def test_main_prints_both_names(monkeypatch, capsys):
    answers = iter(["Ada", "Bob"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))

    main()

    out = capsys.readouterr().out
    assert "Ada: [65, 100, 97]" in out
    assert "Bob: [66, 111, 98]" in out
