
print("selecione um dia da semana")
print("[1] segunda-feira")
print("[2] terça-feira")
print("[3] quarta-feira")
print("[4] quinta-feira")
print("[5] sexta-feira")
print("[6] sabado")
print("[7] domingo")

dia = int(input("selecione um dia da semana de 1 a  7 : "))
match dia :
    case 1:
        print("segunda")
    case 2:
        print("terça")
    case 3:
        print("quarta")
    case 4:
        print("quinta")
    case 5:
        print("sexta")
    case 6:
        print("sabado")
    case 7:
        print("domingo")