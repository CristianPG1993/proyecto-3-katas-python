'''Calcula la diferencia total en los valores de una lista. Usa la función reduce().'''


from functools import reduce

numeros = [10, 5, 2]
diferencia_total = reduce(lambda x, y: x - y, numeros)

print(diferencia_total)  # Salida: 3