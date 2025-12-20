'''Crea una función que busque y devuelva el primer elemento duplicado en una lista dada.'''

def primer_duplicado(lista):
    vistos = set()
    for elemento in lista:
        if elemento in vistos:
            return elemento
        vistos.add(elemento)
    return None

# Ejemplo de uso
lista = [1, 2, 3, 4, 2, 5]
resultado = primer_duplicado(lista)
print(f"El primer elemento duplicado es: {resultado}")  # Salida: El primer elemento duplicado es: 2