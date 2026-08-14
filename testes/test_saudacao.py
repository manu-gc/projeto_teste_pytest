from saudacao import saudacao

def test_saudacao_joao():
    assert saudacao("João") == "Olá, João! Seja bem-vindo."

def test_saudacao_maria():
    assert saudacao("Maria") == "Olá, Maria! Seja bem-vindo."

def test_saudacao_vazio():
    assert saudacao("") == "Olá, ! Seja bem-vindo."
