'''Crea una función que tome un nombre completo y una lista de empleados, 
busque el nombre en la lista y devuelva el puesto del empleado si se encuentra; 
de lo contrario, devuelve un mensaje indicando que la persona no trabaja aquí.'''


def buscar_empleado(nombre_completo, lista_empleados):
    for empleado in lista_empleados:
        if empleado['nombre'] == nombre_completo:
            return empleado['puesto']
    return "La persona no trabaja aquí."

# Ejemplo de uso
empleado = [
    {'nombre': 'Ana', 'puesto': 'Desarrolladora'},
    {'nombre': 'Luis', 'puesto': 'Diseñador'},
    {'nombre': 'Marta', 'puesto': 'Gerente'},
]

nombre_a_buscar = input("Ingresa el nombre del empleado a buscar: ").capitalize()
puesto = buscar_empleado(nombre_a_buscar, empleado)
print(f"Puesto de {nombre_a_buscar}: {puesto}")  # Salida: Puesto de Luis: Diseñador