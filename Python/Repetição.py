import os

while True:
    
    os.system("cls")
    numero1 = float(input("digite o primeiro número: "))
    numero2 = float(input("digite o segundo número: "))

    resultado = numero1 * numero2

    print(f"\nO resultado da multiplicação é {numero1} x {numero2} é = {resultado}\n")
    
    continuar = input("Deseja fazer outro calculo? (s/n): ").strip().lower()

    if continuar != 's' :
        print("\nPrograma encerrado. Até logo!")
        break
print("-" * 40)

