from contar_caracteres import contar_caracteres

def test_palavra():
    assert contar_caracteres("Python") == 6

def test_frase():
    assert contar_caracteres("Oi mundo") == 8

def test_vazio():
    assert contar_caracteres("") == 0
