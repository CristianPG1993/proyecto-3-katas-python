'''Escribe un programa en Python que utilice condicionales para determinar el monto final de una compra en una tienda en línea, después de aplicar un descuento. El programa debe:
    a. Solicitar al usuario el precio original de un artículo.
    b. Preguntar si tiene un cupón de descuento (respuesta sí o no).
    c. Si la respuesta es sí, solicitar el valor del cupón de descuento.
    d. Aplicar el descuento al precio original, siempre que el valor del cupón sea válido (mayor a cero).
    e. Mostrar el precio final de la compra, considerando o no el descuento.
    f. Usar estructuras de control de flujo (if, elif, else) para llevar a cabo las acciones.'''


def calcular_precio_final():
    try:
        precio_original = float(input("Introduce el precio original del artículo: "))
        if precio_original < 0:
            print("El precio no puede ser negativo.")
            return

        tiene_cupon = input("¿Tienes un cupón de descuento? (sí/no): ").strip().lower()

        if tiene_cupon == 'sí' or tiene_cupon == 'si':
            valor_cupon = float(input("Introduce el valor del cupón de descuento: "))
            if valor_cupon > 0:
                precio_final = precio_original - valor_cupon
                if precio_final < 0:
                    precio_final = 0  # El precio final no puede ser negativo
                print(f"El precio final después del descuento es: {precio_final:.2f}")
            else:
                print("El valor del cupón debe ser mayor a cero. No se aplicará ningún descuento.")
                print(f"El precio final es: {precio_original:.2f}")
        elif tiene_cupon == 'no':
            print(f"El precio final es: {precio_original:.2f}")
        else:
            print("Respuesta no válida. Por favor, responde con 'sí' o 'no'.")
    except ValueError:
        print("Entrada no válida. Por favor, ingresa valores numéricos para el precio y el cupón.")


calcular_precio_final()