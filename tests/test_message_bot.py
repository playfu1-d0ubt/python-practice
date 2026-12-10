"""Tests for the secret message bot."""

import pytest

from message_bot import decode, decode_message, encode, encode_message


def test_encode_message():
    assert encode_message("Hi") == [72, 105]


def test_decode_message():
    assert decode_message("72, 105") == "Hi"


def test_decode_message_rejects_a_bad_code(capsys):
    assert decode_message("72, nope") is None
    assert "isn't a valid character code" in capsys.readouterr().out


@pytest.mark.parametrize("text", ["72, 105", "72,105"])
def test_decode_message_ignores_spaces(text):
    assert decode_message(text) == "Hi"


def test_encode_prints_the_codes(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda prompt="": "Hi")
    encode()
    assert capsys.readouterr().out.strip() == "Encoded: 72, 105"


def test_decode_prints_the_text(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda prompt="": "72,105")
    decode()
    assert capsys.readouterr().out.strip() == "Decoded: Hi"
