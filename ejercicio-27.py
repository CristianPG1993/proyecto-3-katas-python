'''Crea una función que calcule el promedio de una lista de números.'''


def calcular_promedio(numeros):
    if not numeros:
        return 0  # Manejo de lista vacía
    return sum(numeros) / len(numeros)

# Ejemplo de uso
lista_numeros = [4, 8, 15, 16, 23, 42]
promedio = calcular_promedio(lista_numeros)
print(f"El promedio es: {promedio}")  # Salida: El promedio es: 18.0