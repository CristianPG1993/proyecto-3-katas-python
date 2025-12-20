'''Crea una función que retorne las palabras de una lista que comiencen con una letra en específico.
 Usa la función filter().'''


def filtrar_palabras_por_letra(palabras, letra_inicial):
    return list(filter(lambda palabra: palabra.startswith(letra_inicial), palabras))

# Ejemplo de uso
lista_palabras = ["manzana", "banana", "cereza", "mango", "pera"]
letra = "m" # Filtrar palabras que comienzan con 'm'
resultado = filtrar_palabras_por_letra(lista_palabras, letra)
print(resultado)  # Salida: ['manzana', 'mango']