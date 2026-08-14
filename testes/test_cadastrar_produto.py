from cadastrar_produto import cadastrar_produto

def test_mouse():
    assert "Mouse" in cadastrar_produto("Mouse", 50, 10)

def test_preco():
    assert "R$ 89.90" in cadastrar_produto("Teclado", 89.90, 5)

def test_estoque():
    assert "15 unidades" in cadastrar_produto("Monitor", 1000, 15)
