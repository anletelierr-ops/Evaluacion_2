from random import randint

num1 = int(input("Ingrese límite inferior: "))
num2 = int(input("Ingrese límite superior: "))

while num1 >= num2:
    print("Error: El límite inferior debe ser menor que el límite superior.")
    num1 = int(input("Ingrese límite inferior de nuevo: "))
    num2 = int(input("Ingrese límite superior de nuevo: "))

numero_secreto = randint(num1, num2)

if numero_secreto % 2 != 0:  
    if (numero_secreto + 1) <= num2:
        numero_secreto = numero_secreto + 1
    else:
        numero_secreto = numero_secreto - 1

intentos_maximos = 3
intento_actual = 0
adivino = False

intento1 = None
intento2 = None
distancia1 = None
distancia2 = None

while intento_actual < intentos_maximos and not adivino:
    intento_actual += 1
    if intento_actual == 1:
        intento = int(input("\nIntente adivinar: "))
        intento1 = intento
    elif intento_actual == 2:
        intento = int(input("\nIntente de nuevo: "))
        intento2 = intento
    else:
        intento = int(input("\nIntente la última vez: "))
        
    if intento == numero_secreto:
        adivino = True
    else:

     if intento < numero_secreto:
            print("El número es mayor.")
     else:
            print("El número es menor.")

if intento_actual == 2:
            print("Te daré una pista:")
            distancia1 = abs(numero_secreto - intento1)
            distancia2 = abs(numero_secreto - intento2)

            if distancia2 < distancia1:
                print(f"El número que buscas está más cerca de {intento2} que de {intento1}")
            else:
                print(f"El número que buscas está más cerca de {intento1} que de {intento2}")


if adivino:
    print("Felicitaciones, pudiste adivinar.")
else:
    print("Perdiste.")
    print(f"El número era: {numero_secreto}")