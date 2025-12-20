'''Escribe una función que reciba una cadena de texto como 
parámetro y devuelva un diccionario con las frecuencias de 
cada letra en la cadena. Los espacios no deben ser considerados.'''


def contador(cadena):
    frecuencias = {}
    for letra in cadena.lower():
        if letra != ' ':
            if letra in frecuencias:
                frecuencias[letra] = frecuencias.get(letra,0) + 1
    return frecuencias

# Ejemplo de uso
texto = "hola mundo"
frecuencias = contador(texto)
print(frecuencias)