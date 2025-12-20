'''Escribe una función que tome una lista de palabras y una palabra objetivo como parámetros. 
La función debe devolver una lista con todas las palabras de la lista original que contengan 
la palabra objetivo.'''


def filtrar_palabras(lista_palabras, palabra_objetivo):
    return [palabra for palabra in lista_palabras if palabra_objetivo in palabra]


# Ejemplo de uso
palabras = ["manzana", "banana", "cereza", "manzanilla", "pera"]
objetivo = "manza"
resultado = filtrar_palabras(palabras, objetivo)

print("Lista original:", palabras)
print("Palabras que contienen '", objetivo, "' como la palabra objetivo:", resultado)  # Salida: ['manzana', 'manzanilla']