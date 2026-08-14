from calcular_area import calcular_area

def test_area_1():
    assert calcular_area(5, 2) == 10

def test_area_2():
    assert calcular_area(3, 3) == 9

def test_area_zero():
    assert calcular_area(0, 10) == 0
