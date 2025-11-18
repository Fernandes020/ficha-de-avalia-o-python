viagem = 400
alojamento =250
alimentação =150
museus =75
print("---------viagem contigo-------")
print("[1] -  viagem para paris")
print("[2] -  viagem para paris com alojamento")
print("[3] -  viagem para paris com alojamento e direito a alimentação")
print("[4] -  viagem para paris com alojamento e museus")
print("[5] -  cancelar viagem")

opcao = int(input("escolha uma das opções a cima (1-5): "))

match opcao: 
    case 1:
        total = viagem
    case 2:
        total = viagem + alojamento
    case 3:
        total = viagem + alojamento + alimentação
    case 4:
        total = viagem + alojamento + museus
    case 5:
        print("viagem cancelado")

print("ira gastar um total de:", total, "euros")
