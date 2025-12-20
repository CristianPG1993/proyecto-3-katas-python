'''Escribe una función que tome una lista de números como parámetro y un valor opcional 
nota_aprobado (por defecto 5). La función debe calcular la media de los números en la lista 
y determinar si la media es mayor o igual que nota_aprobado. Si es así, el estado será "aprobado";
de lo contrario, "suspenso". La función debe devolver una tupla que contenga la media y el estado.'''


def evaluar_nota(numeros, nota_aprobado=5):
    if not numeros:
        return (0, "suspenso")  # Manejo del caso de lista vacía

    media = sum(numeros) / len(numeros)
    estado = "aprobado" if media >= nota_aprobado else "suspenso"
    return (media, estado)

# Ejemplo de uso
notas = [6, 7, 8, 5, 4]
resultado = evaluar_nota(notas)
print("Media:", resultado[0])
print("Estado:", resultado[1])  # Salida: Media: 6.0, Estado: aprobado