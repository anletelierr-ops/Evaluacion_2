PRECIO_MEDICAMENTOS_BASE = 60000
PRECIO_DESPACHO_BASE = 8000


def mostrar_menu():
    print("---- Sistema de Cálculo de Medicamentos ----")
    print("1. Calcular valor de medicamentos y despacho")
    print("2. Salir")


def opcion_menu():
    while True:
        try:
            opcion = int(input("Ingrese una opción: "))
            return opcion
        except ValueError:
            print("La opción debe ser un número.")


def calcular_valores():
    edad = int(input("Ingrese su edad: "))
    tramo = input("Ingrese su tramo (A, B, C o D): ").strip().upper()

    descuento_meds = 0.0
    descuento_despacho = 0.0

    if edad <= 30:
        if tramo == "A" or tramo == "B":
            descuento_meds = 0.18
        elif tramo == "C" or tramo == "D":
            descuento_meds = 0.12
    elif 31 <= edad <= 60:
        if tramo == "A" or tramo == "B":
            descuento_meds = 0.12
        elif tramo == "C" or tramo == "D":
            descuento_meds = 0.08
    else: 
        descuento_meds = 0.0

    if tramo == "A" or tramo == "B":
        descuento_despacho += 0.10

    if edad >= 55:
        descuento_despacho += 0.05

    valor_medicamentos_final = int(
        PRECIO_MEDICAMENTOS_BASE * (1 - descuento_meds)
    )
    valor_despacho_final = int(PRECIO_DESPACHO_BASE * (1 - descuento_despacho))

    print(f"El valor de medicamentos es: {valor_medicamentos_final}")
    print(f"El valor del despacho es: {valor_despacho_final}\n")