numero_conta = input(" Digite o numero da sua conta:")
nome_conta = input ("digite seu nome:")
saldo_conta = float(input("Digite seu saldo atual:"))

conta = (numero_conta , nome_conta , saldo_conta)

print (f"Dados completos:{conta}")
print (f"Nome do cliente: {conta[1]}")
print (f"Saldo: {conta[2]:.2f}")

