from random import randint

num1 = int(input("Ingrese límite inferior: "))
num2 = int(input("Ingrese límite superior: "))

numero_secreto = randint(num1, num2)

if numero_secreto % 2 != 0:  # Si el número generado es impar...
    if (numero_secreto + 1) <= num2:
        numero_secreto = numero_secreto + 1
    else:
        numero_secreto = numero_secreto - 1


intento1 = int(input("\nIntente adivinar: "))

if intento1 == numero_secreto:
    print("Felicitaciones, pudiste adivinar.")
else:
    if intento1 < numero_secreto:
        print("El número es mayor.")
    else:
        print("El número es menor.")

    intento2 = int(input("\nIntente de nuevo: "))

    if intento2 == numero_secreto:
        print("Felicitaciones, pudiste adivinar.")
    else:
        if intento2 < numero_secreto:
            print("El número es mayor.")
        else:
            print("El número es menor.")

        print("Te daré una pista:")
        distancia1 = abs(numero_secreto - intento1)
        distancia2 = abs(numero_secreto - intento2)

        if distancia2 < distancia1:
            print(
                f"El número que buscas está más cerca de {intento2} que de {intento1}"
            )
        else:
            print(
                f"El número que buscas está más cerca de {intento1} que de {intento2}"
            )

        intento3 = int(input("\nIntente la última vez: "))

        if intento3 == numero_secreto:
            print("Felicitaciones, pudiste adivinar.")
        else:
            print("Perdiste.")
            print(f"El número era: {numero_secreto}")