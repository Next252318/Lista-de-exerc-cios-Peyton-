estoque = []

nome =input ("Digite seu nome:")
preco = float(input("digite o preco:"))
quantidade = int(input("digite a quantidade:"))

produto_info = (nome , preco)
produto_qtd = {"qtd":
 quantidade}

produto_completo = [produto_info , produto_qtd]
estoque.append(produto_completo)
print(estoque)