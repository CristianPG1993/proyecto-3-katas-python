'''Crea una función que convierta una variable en una cadena de texto y 
enmascare todos los caracteres con el carácter '#' excepto los últimos cuatro.'''

def enmascarar_variable(variable):
    cadena = str(variable)
    longitud = len(cadena)
    if longitud <= 4:
        return cadena
    else:
        enmascarado = '#' * (longitud - 4) + cadena[-4:]
        return enmascarado
    
# Ejemplo de uso
variable_ejemplo = 1234567890
resultado = enmascarar_variable(variable_ejemplo)
print(f"Variable enmascarada: {resultado}")  # Salida: Variable enmascarada: ######7890