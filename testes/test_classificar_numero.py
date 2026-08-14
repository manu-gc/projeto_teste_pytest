from classificar_numero import classificar_numero

def test_positivo():
    assert classificar_numero(5) == "Positivo"

def test_negativo():
    assert classificar_numero(-2) == "Negativo"

def test_zero():
    assert classificar_numero(0) == "Zero"
