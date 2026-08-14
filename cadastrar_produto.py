def cadastrar_produto(nome, preco, estoque):
    resultado = f"Produto: {nome}\nPreço: R$ {preco:.2f}\nEstoque: {estoque} unidades"
    print(resultado)
    return resultado