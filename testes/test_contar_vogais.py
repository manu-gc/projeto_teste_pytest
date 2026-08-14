from contar_vogais import contar_vogais

def test_python():
    assert contar_vogais("Python") == 1

def test_aeiou():
    assert contar_vogais("aeiou") == 5

def test_sem_vogal():
    assert contar_vogais("rhythm") == 0
