'''Crea una función que cuente el número de caracteres en una cadena de texto dada.'''


def contar_caracteres(cadena):
    return len(cadena)

# Ejemplo de uso
texto = "Hola, ¿cómo estás?"
longitud = contar_caracteres(texto)
print(f"La cadena tiene {longitud} caracteres.")  # Salida: La cadena tiene 18 caracteres.