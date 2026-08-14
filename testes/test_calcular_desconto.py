from calcular_desconto import calcular_desconto

def test_desconto_10():
    assert calcular_desconto(100, 10) == 90

def test_desconto_50():
    assert calcular_desconto(200, 50) == 100

def test_sem_desconto():
    assert calcular_desconto(80, 0) == 80
