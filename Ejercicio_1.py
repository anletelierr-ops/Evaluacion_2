PRECIO_MEDS_BASE = 60000
PRECIO_DESPACHO_BASE = 8000

while True:
    print("---- Menu ---")
    print("1. Calcular valores")
    print("2. Salir")

    try:
        opcion = int(input("Ingrese una opción: "))
    except ValueError:
        print("La opción debe ser un número.\n")
        continue

    if opcion == 1:
        edad = int(input("Ingrese su edad: "))
        tramo = input("Ingrese su tramo (A, B, C o D): ").strip().upper()

        descuento_meds = 0.0
        descuento_despacho = 0.0

        if edad <= 30:
            descuento_meds = 0.18 if tramo in ["A", "B"] else 0.12
        elif 31 <= edad <= 60:
            descuento_meds = 0.12 if tramo in ["A", "B"] else 0.08
        else:
            descuento_meds = 0.0

        if tramo in ["A", "B"]:
            descuento_despacho += 0.10
            if edad >= 55:
              descuento_despacho += 0.05

        valor_medicamentos = int(PRECIO_MEDS_BASE * (1 - descuento_meds))
        valor_despacho = int(PRECIO_DESPACHO_BASE * (1 - descuento_despacho))

        print(f"El valor de medicamentos es: {valor_medicamentos}")
        print(f"El valor del despacho es: {valor_despacho}\n")

    elif opcion == 2:
        print("Gracias por usar el sistema")
        break
    else:
        print("La opción no es válida\n")