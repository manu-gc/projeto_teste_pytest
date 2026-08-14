from contagem_regressiva import contagem_regressiva

def test_5():
    assert contagem_regressiva(5) == [5,4,3,2,1,0]

def test_3():
    assert contagem_regressiva(3) == [3,2,1,0]

def test_0():
    assert contagem_regressiva(0) == [0]
