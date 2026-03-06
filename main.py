from funcoes import *


print("===========")
print("BEM VINDO AO SISTEMA DO BILHETE UNICO😁")
print("=========== \n\n")

while True:

    conta_usuario = cadastro_usuario()

    if conta_usuario != "cpf-invalido":
        print("Usuário cadastro com sucesso! \n")

    while True:
        menu_opcoes()
        
        opcao_escolhida = input("Qual opção você deseja?")

        match opcao_escolhida:
            case "1":  recarregue(conta_usuario)
            case "2":  passar_catraca(conta_usuario)
            case "3":  ver_saldo(conta_usuario)
            case "4":  ver_extrato(conta_usuario)
            case "5":
                print("Encerrando o sistema...")
                break
    break