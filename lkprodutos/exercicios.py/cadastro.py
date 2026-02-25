produtos = []
precos = []

print ("  Cadastro de produtos  ")

for i in range (4):
    nome = input ("Digite o nome do produto :")
    preco = float(input(f"digite o preco do prduto :"))
    produtos.append(nome)
    precos.append(float(preco))

# exibição #

print(" carrinho de compras")
print ("produtos", produtos )
print (f"precos {precos}" )
print (f"primeiro produto: {produtos [0]} -R$ {precos[0]}")
print (f"Ultimo produto: {produtos [3]} -R$ {precos[3]}")

# Cauculo total #

total = sum(precos)
print (f"valor total da compra: {total: }")

# alteracao #

print (" Altecao do produto")
novo_produto = input(" Digite o nome do novo produto para a posição 1:")
novo_preco = float(input("Digite o preço do novo produto:"))

produtos[1] = novo_produto
precos[1] = novo_preco

# lista atualizada #

print ("produtos", produtos )
print ("precos", precos)