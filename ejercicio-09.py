'''Escribe una función que tome una lista de nombres de mascotas como parámetro y 
devuelva una nueva lista excluyendo ciertas mascotas prohibidas en España. 
La lista de mascotas a excluir es ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]. 
Usa la función filter().'''

def filtrar_mascotas(lista_mascotas):
    mascotas_prohibidas = {"Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"}
    return list(filter(lambda mascota: mascota not in mascotas_prohibidas, lista_mascotas))

# Ejemplo de uso
mascotas = ["Perro", "Gato", "Mapache", "Tigre", "Hamster", "Cocodrilo"]
resultado = filtrar_mascotas(mascotas)
print(resultado)  # Salida: ['Perro', 'Gato', 'Hamster']
