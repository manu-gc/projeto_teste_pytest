from calcular_media import calcular_media

def test_media_1():
    assert calcular_media(7, 7, 7) == 7

def test_media_2():
    assert calcular_media(10, 5, 5) == 20/3

def test_media_zero():
    assert calcular_media(0, 0, 0) == 0
