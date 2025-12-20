'''Concatena una lista de palabras. Usa la función reduce().'''

from functools import reduce

palabras = ["Hola", "Antonio", "esto", "es", "Python"]
frase_concatenada = reduce(lambda x, y: x + " " + y, palabras)

print(frase_concatenada)  # Salida: "Hola Antonio esto es Python"