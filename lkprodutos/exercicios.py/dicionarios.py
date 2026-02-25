
cliente = {}

cliente ['nome'] = input("digite seu nome:")
cliente ['idade'] = input ("Digite sua idade:")
cliente ['cidade'] = input ("Digite sua cidade:")
cliente ['telefone'] = input ("Digite seu telefone:")

print ("informações do cliente")

for chave , valor in cliente.items():
    print (f"{chave.capitalize()}: {valor}")


    
