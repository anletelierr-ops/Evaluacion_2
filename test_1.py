import utils_1 as u

while True:
    u.mostrar_menu()
    opcion = u.opcion_menu()

    if opcion == 1:
        u.calcular_valores()
    elif opcion == 2:
        print("Gracias por usar el sistema")
        break
    else:
        print("La opción no es válida")