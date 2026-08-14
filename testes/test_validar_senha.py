from validar_senha import validar_senha

def test_valida():
    assert validar_senha("abc12345") == "Senha válida"

def test_curta():
    assert validar_senha("abc") == "Senha inválida"

def test_sem_numero():
    assert validar_senha("abcdefgh") == "Senha inválida"
