from verificar_aprovacao import verificar_aprovacao

def test_aprovado():
    assert verificar_aprovacao(8) == "Aprovado"

def test_recuperacao():
    assert verificar_aprovacao(6) == "Recuperação"

def test_reprovado():
    assert verificar_aprovacao(4) == "Reprovado"
