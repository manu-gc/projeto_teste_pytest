from calcular_imc import calcular_imc

def test_imc_1():
    assert round(calcular_imc(70, 1.75), 2) == 22.86

def test_imc_2():
    assert round(calcular_imc(80, 2), 2) == 20.00

def test_imc_3():
    assert round(calcular_imc(50, 1.60), 2) == 19.53
