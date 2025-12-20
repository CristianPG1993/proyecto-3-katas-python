'''Genera un programa que nos indique si es de noche, 
de día o de tarde según la hora proporcionada por el usuario.'''


def determinar_momento_dia(hora):
    if 6 <= hora < 12:
        return "Es de día."
    elif 12 <= hora < 20:
        return "Es de tarde."
    elif (20 <= hora <= 23) or (0 <= hora < 6):
        return "Es de noche."
    else:
        return "Hora no válida. Por favor, ingresa una hora entre 0 y 23."

try:
    hora_usuario = int(input("Introduce la hora (0-23): "))
    mensaje = determinar_momento_dia(hora_usuario)
    print(mensaje)
except ValueError:
    print("Entrada no válida. Por favor, ingresa un número entero entre 0 y 23.")

    