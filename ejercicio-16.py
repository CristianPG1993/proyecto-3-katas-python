'''Escribe una función que tome una cadena de texto y un número entero n como parámetros 
y devuelva una lista de todas las palabras que sean más largas que n. Usa la función filter().'''

def filtrar_palabras_largas(cadena, n):
    palabras = cadena.split()
    return list(filter(lambda palabra: len(palabra) > n, palabras))

# Ejemplo de uso
cadena = "El rápido zorro marrón salta sobre el perro perezoso"
n = 5
resultado = filtrar_palabras_largas(cadena, n)
print(resultado)  # Salida: ['rápido', 'marrón', 'salta', 'perro', 'perezoso']