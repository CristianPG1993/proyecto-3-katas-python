'''Genera una función que, para un conjunto de caracteres, devuelva una lista de tuplas 
con cada letra en mayúsculas y minúsculas. Las letras no pueden estar repetidas.
 Usa la función map().'''


def letras_mayus_minus(conjunto):
    conjunto_sin_repetidos = set(conjunto)
    return list(map(lambda letra: (letra.upper(), letra.lower()), conjunto_sin_repetidos)) 

# Ejemplo de uso
conjunto = {'a', 'b', 'c', 'a', 'b'}
resultado = letras_mayus_minus(conjunto)
print(resultado)  # Salida: [('A', 'a'), ('B', 'b'), ('C', 'c')]