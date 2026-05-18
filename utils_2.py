from random import randint

def generar_y_ajustar_numero(num1, num2):
    """Genera el número aleatorio y aplica las reglas para que sea par."""
    numero = randint(num1, num2)
    
    if numero % 2 != 0:
        if numero + 1 <= num2:
            return numero + 1
        else:
            return numero - 1
    return numero

def evaluar_intento(intento, numero_final):
    """Compara el intento con el número final y dice si es mayor o menor."""
    if numero_final > intento:
        return "El número es mayor."
    else:
        return "El número es menor."

def obtener_intento_mas_cercano(intento1, intento2, numero_final):
    """Calcula cuál de los dos intentos estuvo más cerca del número correcto."""
    distancia1 = abs(numero_final - intento1)
    distancia2 = abs(numero_final - intento2)
    
    if distancia2 < distancia1:
        return intento2, intento1
    else:
        return intento1, intento2
