'''Genera una función que convierta una lista de tuplas a una lista de strings.
 Usa la función map().'''

# Convertimos cada tupla en un string, transformando primero
# sus elementos a texto y uniéndolos con ': '.

def tuplas_a_strings(lista_tuplas):
    return list(map(lambda tupla: ': '.join(map(str, tupla)), lista_tuplas))

# Ejemplo de uso
tuplas = [(1, 'manzana'), (2, 'banana'), (3, 'cereza')]
resultado = tuplas_a_strings(tuplas)
print(resultado)  # Salida: ['1: manzana', '2: banana', '3: cereza']