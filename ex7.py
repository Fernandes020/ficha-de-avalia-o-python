print("[1] soma")
print("[2] subtração")
print("[3] multiplicação ")
print("[4] divisao")

n1 = int(input("Digite o primeiro numero: "))
n2 = int(input("Digite o segundo numero: "))
 
operacao = int(input("digite a opção: "))

match operacao :
    case 1:
        operacao = n1 + n2
    case 2:
        operacao = n1 - n2
    case 3:
        operacao = n1 * n2
    case 4:
        operacao = n1 / n2
print("o resultado da sua operacao é {} ".format(operacao))