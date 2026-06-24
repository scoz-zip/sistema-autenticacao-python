from usuarios import cadastrar_usuario, login

while True:

    print("\n=== SISTEMA DE LOGIN ===")
    print("1 - Cadastrar")
    print("2 - Login")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":

        email = input("Digite o e-mail: ")
        senha = input("Digite a senha: ")
        usuario = input("Digite o nome de usuário: ")
        
        cadastrar_usuario(usuario, email, senha)
    
    elif opcao == "2":
        
        email = input("E-mail: ")
        senha = input("Senha: ")
        
        login(email, senha)
        
    elif opcao == "3":
        
        print("Encerrando o sistema...")
        break
        
    else:
        
        print("Opção inválida!")
        