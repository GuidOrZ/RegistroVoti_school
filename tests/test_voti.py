import pytest

from registro.voti import (
    media,
    voto_valido,
    esito,
    voto_massimo,
    voto_minimo
)


def test_media():
    assert media([6, 8, 10]) == 8.00


def test_media_decimali():
    assert media([7, 8, 8]) == 7.67


def test_media_vuota():
    with pytest.raises(ValueError):
        media([])


def test_voto_valido():
    assert voto_valido(8) is True


def test_voto_limiti():
    assert voto_valido(1) is True
    assert voto_valido(10) is True


def test_voto_non_valido():
    assert voto_valido(0) is False
    assert voto_valido(11) is False


def test_voto_tipo_errato():
    assert voto_valido("8") is False
    assert voto_valido(True) is False


def test_esito_promosso():
    assert esito([6, 8, 10]) == "Promosso"


def test_esito_insufficiente():
    assert esito([4, 5, 5]) == "Insufficiente"


def test_esito_vuoto():
    with pytest.raises(ValueError):
        esito([])


def test_voto_massimo():
    assert voto_massimo([4, 8, 10]) == 10


def test_voto_massimo_un_voto():
    assert voto_massimo([7]) == 7


def test_voto_massimo_vuoto():
    with pytest.raises(ValueError):
        voto_massimo([])


def test_voto_minimo():
    assert voto_minimo([4, 8, 10]) == 4


def test_voto_minimo_un_voto():
    assert voto_minimo([7]) == 7


def test_voto_minimo_vuoto():
    with pytest.raises(ValueError):
        voto_minimo([])

