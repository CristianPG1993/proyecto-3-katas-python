'''Escribe un programa que pida al usuario que introduzca su edad. 
Si el usuario ingresa un valor no numérico o un valor fuera del rango esperado 
(por ejemplo, menor que 0 o mayor que 120), maneja las excepciones adecuadamente.'''


def pedir_edad():
    try:
        edad = int(input("Por favor, introduce tu edad: "))
        if edad < 0 or edad > 120:
            raise ValueError("La edad debe estar entre 0 y 120.")
    except ValueError as e:
        print(f"Error: {e}")
    else:
        print(f"Has introducido una edad válida: {edad} años.")

pedir_edad()
