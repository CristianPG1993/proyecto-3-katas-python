'''Genera una función que, al recibir una frase, devuelva una lista con la longitud de cada palabra.
 Usa la función map().'''


def longitudes_palabras(frase):
    palabras = frase.split() # ['los', 'gatos', 'son', 'geniales']
    return list(map(len, palabras))

# Ejemplo de uso
frase = "Los gatos son geniales"
resultado = longitudes_palabras(frase)
print(resultado)  # Salida: [3, 5, 3, 8]