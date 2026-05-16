from datetime import datetime
from os import system as limptela
limptela("cls")

print("Bem vindo à Festa do Peão de Sertãozinho!!!")
print("Para entrar, você precisa ser maior de idade.")
ano_nascimento = int(input("Digite o seu ano de nascimento: "))

idade = datetime.now().year - ano_nascimento
# if: SE
# else: SENÃO    

if idade > 0 and idade <= 3:
    limptela("cls")
    print("Você é um bebê.")

elif idade > 3 and idade <= 10:
    limptela("cls")
    print("Você é uma criança.")

elif idade > 10 and idade <= 13:
    limptela("cls")
    print("Você é um pré adolescente.")

elif idade > 13 and idade <= 17:
    limptela("cls")
    print("Você é um adolescente.")

elif idade > 17 and idade <= 60:
    limptela("cls")
    print("Você é um adulto.")

elif idade > 60 and idade <= 110:
    limptela("cls")
    print("Você é um idoso.")

else:
    limptela("cls")
    print("Você é imortal!!!")

print("Sistema finalizado.")