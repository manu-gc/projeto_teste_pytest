from tabuada import tabuada

def test_inicio():
    assert tabuada(5)[0] == "5 x 1 = 5"

def test_fim():
    assert tabuada(5)[9] == "5 x 10 = 50"

def test_tamanho():
    assert len(tabuada(7)) == 10
