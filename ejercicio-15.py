'''Crea una función lambda que sume 3 a cada número de una lista dada.'''

numeros = [1, 2, 3, 4, 5]
nueva_lista = list(map(lambda x: x + 3, numeros))

print(nueva_lista)  # Salida: [4, 5, 6, 7, 8]