
nota1 = 0
nota2 = 0


opcao = int(input("Digite o numero da opção desejada\n" \
"1. Adição\n"\
"2. Subtracação\n"\
"3. Divisão\n"\
"4. Multiplicação\n"\
"5. Resto da Divisão\n"\
"6. Expoente\n"\
"insira>"))

if (opcao == 1):
    nota1 = float(input("digite o primeiro numero: "))
    nota2 = float(input("digite o segundo numero: "))
    print(f"{nota1}+{nota2}={(nota1+nota2)}")
elif (opcao == 2):
    nota1 = float(input("digite o primeiro numero: "))
    nota2 = float(input("digite o segundo numero: "))
    print(f"{nota1}-{nota2}={(nota1-nota2)}")
elif (opcao == 3):
    nota1 = float(input("digite o primeiro numero: "))
    nota2 = float(input("digite o segundo numero: "))
    print(f"{nota1}/{nota2}={(nota1/nota2)}")
elif (opcao == 4):
    nota1 = float(input("digite o primeiro numero: "))
    nota2 = float(input("digite o segundo numero: "))
    print(f"{nota1}*{nota2}={(nota1*nota2)}")
elif (opcao == 5):
    nota1 = float(input("digite o primeiro numero: "))
    nota2 = float(input("digite o segundo numero: "))
    print(f"{nota1}%{nota2}={(nota1%nota2)}")
elif (opcao == 6):
    nota1 = float(input("digite o primeiro numero: "))
    nota2 = float(input("digite o segundo numero: "))
    print(f"{nota1}**{nota2}={(nota1**nota2)}")
else:
    print("Você digitou uma opção inválida!!!")