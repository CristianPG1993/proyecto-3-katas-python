'''Escribe una función que tome dos parámetros: figura (una cadena que puede ser "rectangulo", "circulo" o "triangulo") y datos (una tupla con los datos necesarios para calcular el área de la figura).'''


import math

def calcular_area(figura, datos):
    if figura == "rectangulo":
        largo, ancho = datos
        return largo * ancho
    elif figura == "circulo":
        radio, = datos
        return math.pi * radio ** 2
    elif figura == "triangulo":
        base, altura = datos
        return (base * altura) / 2
    else:
        raise ValueError("Figura no reconocida. Usa 'rectangulo', 'circulo' o 'triangulo'.")
    

# Ejemplo de uso
area_rectangulo = calcular_area("rectangulo", (5, 10))
area_circulo = calcular_area("circulo", (7,))
area_triangulo = calcular_area("triangulo", (4, 8))

print(f"Área del rectángulo: {area_rectangulo}")
print(f"Área del círculo: {area_circulo}")
print(f"Área del triángulo: {area_triangulo}")