'''Crea una función que solicite al usuario ingresar una lista de nombres y 
luego un nombre para buscar en esa lista. Si el nombre está en la lista, 
imprime un mensaje indicando que fue encontrado; de lo contrario, lanza una excepción.'''


class NombreNoEncontradoError(Exception):
    pass

def buscar_nombre():
    nombres = input("Ingresa una lista de nombres separados por comas: ").split(',')
    nombre_a_buscar = input("Ingresa el nombre que deseas buscar: ")
    nombres = [nombre.strip() for nombre in nombres]  # Limpiar espacios en blanco

    if nombre_a_buscar in nombres:
        print(f"El nombre '{nombre_a_buscar}' fue encontrado en la lista.")
    else:
        raise NombreNoEncontradoError(f"El nombre '{nombre_a_buscar}' no fue encontrado en la lista.")
    

try:
    buscar_nombre()
except NombreNoEncontradoError as e:
    print(e)  # Salida: El nombre 'X' no fue encontrado en la lista.