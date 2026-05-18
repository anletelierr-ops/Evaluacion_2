import utils_2 

while True:
    num1 = int(input("Ingrese límite inferior: "))
    num2 = int(input("Ingrese límite superior: "))
    if num1 < num2:
        break
    print("El límite inferior debe ser menor que el superior. Intente de nuevo.")

numero_final = utils_2.generar_y_ajustar_numero(num1, num2)
adivinado = False


intento1 = int(input("Intente adivinar: "))
if intento1 == numero_final:
    print("Felicitaciones, pudiste adivinar.")
    adivinado = True
else:
    print(utils_2.evaluar_intento(intento1, numero_final))

if not adivinado:
    intento2 = int(input("Intente de nuevo: "))
    if intento2 == numero_final:
        print("Felicitaciones, pudiste adivinar.")
        adivinado = True
    else:
        print(utils_2.evaluar_intento(intento2, numero_final))
        
        cerca, lejos = utils_2.obtener_intento_mas_cercano(intento1, intento2, numero_final)
        print("Te daré una pista:")
        print(f"El número que buscas está más cerca de {cerca} que de {lejos}")

if not adivinado:
    intento3 = int(input("Intente la última vez: "))
    if intento3 == numero_final:
        print("Felicitaciones, pudiste adivinar.")
    else:
        print("Perdiste.")
        print(f"El número era: {numero_final}")
