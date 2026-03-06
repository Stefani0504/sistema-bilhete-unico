

def cadastro_usuario():

    nome = input("Digite seu nome completo:")
    cpf = input("Digite seu CPF:")

    if len(cpf) != 11:
        print("O seu CPF está incorreto!")
        return"cpf-inválido"


    else:
    
        bilhete  = {
            "nome": nome,
            "cpf": cpf,
            "saldo": 0,
            "extrato" : []   
        }

        return bilhete
    

def menu_opcoes():

    print("=== Menu Opções ===")  
    print("[1] RECARREGUE BILHETE")
    print("[2] PASSAR NA CATRACA")
    print("[3] VER SALDO")
    print("[4] VER EXTRATO")
    print("[5] ENCERRAR SISTEMA")


def recarregue(bilhete):
    valor = input("Digite o valor a depositar: R$")

    if not valor.isdigit():
        print("Valor inválido! Digite apenas números inteiros")
        return
    
    valor_int = int(valor)
    
    if valor_int <= 0:
        print("Valor do depósito deve ser maior que 0")
        return
    bilhete["saldo"] += valor_int
    bilhete["extrato"].append(f"Depósito + R$ {valor_int}")
    print("Depósito realizado com sucesso!!")
    





def passar_catraca(bilhete):
    if bilhete["saldo"] >= 4.40 :
        print("Passagem liberada")
        bilhete["saldo"] = bilhete["saldo"] - 4.40
        bilhete["extrato"].append(f"Passagem: R$ 4.40")


    else:
        bilhete["extrato"].append(f"tentativa sem saldo")
        print("mostrar saldo insuficiente")

def ver_saldo(bilhete):
    print(f"Saldo atual R$ {bilhete["saldo"]}")

def ver_extrato(bilhete):
    if len(bilhete["extrato"]) <= 0:
        print("Nenhuma movimentação registrada")
    else:
        for registro in bilhete["extrato"]:
            print(registro)