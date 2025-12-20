'''Escribe una función que reciba una lista de números y calcule su promedio. 
Si la lista está vacía, lanza una excepción personalizada y maneja el error adecuadamente.'''

class ListaVaciaError(Exception):
    pass

def calcular_promedio(numeros):
    if not numeros:
        raise ListaVaciaError("La lista está vacía. No se puede calcular el promedio.")
    return sum(numeros) / len(numeros)

# Ejemplo de uso
try:
    lista_numeros = [3, 5, 7, 9]
    promedio = calcular_promedio(lista_numeros)
    print(f"El promedio es: {promedio}")
except ListaVaciaError as e:
    print(e)  # Salida: La lista está vacía. No se puede calcular el promedio.  

