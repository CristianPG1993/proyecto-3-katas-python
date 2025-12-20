'''Crea una función lambda que sume elementos correspondientes de dos listas dadas.'''

suma_listas = lambda lista1, lista2: list(map(lambda x, y: x + y, lista1, lista2))

# Ejemplo de uso
lista_a = [1, 2, 3]
lista_b = [4, 5, 6]
resultado = suma_listas(lista_a, lista_b)
print(f"La suma de las listas es: {resultado}")  # Salida: La suma de las listas es: [5, 7, 9]