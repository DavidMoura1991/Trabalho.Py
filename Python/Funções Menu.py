import os
import math
import random

def raiz_quadrada():
    numero = float(input("Digite um número para calcular a raiz quadrada: "))
    if numero < 0:
        print("Não e possivel calcular a raiz quadrada de número negativo!")
    else:
        resultado = math.sqrt(numero)
        print(f"A raiz quadrada de {numero} é {resultado}")
    input("Pressione qualquer tecla para continuar...")

def potencia():
    base = float(input("Digite a base: "))
    expoente = float(input("Digite o expoente: "))
    resultado = math.pow(base, expoente)
    print(f"{base} elevado a {expoente} é igual a {resultado}")
    input("Pressione qualquer tecla para continuar...")

def numero_aleatorio():
    inicio = int(input("Digite o valor inicial do intervalo: "))
    fim = int(input("Digite o valor final do intervalo: "))
    if inicio > fim:
        print("O valor inicial deve ser menor ou igual ao valor final!")
    else:
        numero = random.randint(inicio, fim)
        print(f"Número aleatorio gerado entre {inicio} e {fim}: {numero}")
    input("Pressione qualquer tecla para continuar...")

def operacoes_basicas():
    try:
        a = float(input("Digite o primeiro número: "))
        b = float(input("Digite o segundo número: "))
    except ValueError:
        print("Entrada inválida. Certifique-se de digitar números.")
        input("Pressione Enter para continuar...")
        return

    soma = a + b
    subtracao = a - b
    multiplicacao = a * b

    if b == 0:
        divisao = "Erro: divisão por zero"
    else:
        divisao = a / b

    try:
        potencia = math.pow(a, b)
    except (OverflowError, ValueError):
        potencia = "Erro (entrada inválida)"

    print("\nResultados:")
    print(f"{a} + {b} = {soma}")
    print(f"{a} - {b} = {subtracao}")
    print(f"{a} * {b} = {multiplicacao}")
    print(f"{a} / {b} = {divisao}")
    print(f"{a} ^ {b} = {potencia}")
    input("Pressione Enter para continuar...")

def main():

    while True:
        os.system("cls")
        print("\n=== MENU DE OPÇÕES ===")
        print("1 - Raiz Quadrada")
        print("2 - Potência")
        print("3 - Número Randômico")
        print("4 - Operações Básicas")
        print("5 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            raiz_quadrada()
        elif opcao == '2':
            potencia()
        elif opcao == '3':
            numero_aleatorio()
        elif opcao == '4':
            operacoes_basicas()
        elif opcao == '5':
            print("Saindo do programa... Até mais!")
            break
        else:
            print("Opção invalda! Tente novamente.")

if __name__ == "__main__":
    main()
