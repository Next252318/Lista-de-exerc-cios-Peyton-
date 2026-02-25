usuarios = []

nome  = input("Digite seu nome")
senha  = input ("Digite sua senha")

novo_usuario = {
 "Nome": nome,
        "Senha": senha
}
usuarios.append(novo_usuario)
print (" Dados Cadastrados ")
print (f"Dicionario completo: {usuarios}")
