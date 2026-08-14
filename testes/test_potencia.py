from potencia import potencia

def test_potencia_1():
    assert potencia(2, 3) == 8

def test_potencia_2():
    assert potencia(5, 2) == 25

def test_potencia_3():
    assert potencia(10, 0) == 1
