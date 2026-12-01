import pytest
from registro.voti import media, voto_valido

def test_voto_valido():
    assert voto_valido(6) is True


def test_voto_limiti():
    assert voto_valido(1) is True
    assert voto_valido(10) is True


def test_voto_non_valido():
    assert voto_valido(0) is False
    assert voto_valido(11) is False
    assert voto_valido(-1) is False


def test_voto_tipo_errato():
    assert voto_valido("8") is False
    assert voto_valido(None) is False
    assert voto_valido(True) is False