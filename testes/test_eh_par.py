from eh_par import eh_par

def test_par():
    assert eh_par(4) == True

def test_impar():
    assert eh_par(5) == False

def test_zero():
    assert eh_par(0) == True
