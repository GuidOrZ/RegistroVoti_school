import pytest

from registro.voti import esito, voto_massimo, voto_minimo

def test_esito_promosso():
    assert esito([6, 7, 8]) == "Promosso"

def test_esito_insufficiente():
    assert esito([4, 5, 5]) == "Insufficiente"

def test_esito_soglia_sei():
    assert esito([6, 6, 6]) == "Promosso"

def test_esito_lista_vuota():
    with pytest.raises(ValueError):
        esito([])

def test_voto_massimo():
    assert voto_massimo([4, 8, 6, 9]) == 9

def test_voto_massimo_un_voto():
    assert voto_massimo([7]) == 7

def test_voto_massimo_lista_vuota():
    with pytest.raises(ValueError):
        voto_massimo([])

def test_voto_minimo():
    assert voto_minimo([4, 8, 6, 9]) == 4

def test_voto_minimo_un_voto():
    assert voto_minimo([7]) == 7

def test_voto_minimo_lista_vuota():
    with pytest.raises(ValueError):
        voto_minimo([])
