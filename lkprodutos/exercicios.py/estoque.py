estoque = []

print ("cadastro do estoque")

for i in (1 , 5):
    quantidade = int(input("Digite a quantidade em estoque:"))
    estoque.append(quantidade)
    print (" - " * 30)

    print (f"lista completa dos produtos: {estoque}")
    print (f"Estoque do primeiro produto: {estoque[0]}")
    print (f"estoque do ultimo produto: {estoque [-1]}")
    print (f" Total de produtos {len(estoque)}")
