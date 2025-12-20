'''Crea una función que determine si dos palabras son anagramas, es decir, 
si están formadas por las mismas letras pero en diferente orden.'''


def son_anagramas(palabra1, palabra2):
    return sorted(palabra1.lower()) == sorted(palabra2.lower())

# Ejemplo de uso
palabra1 = "amor"
palabra2 = "roma"
if son_anagramas(palabra1, palabra2):
    print(f'"{palabra1}" y "{palabra2}" son anagramas.')
else:
    print(f'"{palabra1}" y "{palabra2}" no son anagramas.')  # Salida: "amor" y "roma" son anagramas.

# Otro ejemplo de uso
palabra3 = "hola"
palabra4 = "mundo"
if son_anagramas(palabra3, palabra4):
    print(f'"{palabra3}" y "{palabra4}" son anagramas.')
else:
    print(f'"{palabra3}" y "{palabra4}" no son anagramas.')  # Salida: "hola" y "mundo" no son anagramas.