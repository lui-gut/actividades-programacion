def es_triangulo_rectangulo(a, b, c):
    """
    Verifica si tres lados forman un triángulo rectángulo.
    """
    # Ordenar para identificar hipotenusa
    lados = sorted([a, b, c])
    cateto1 = lados[0]
    cateto2 = lados[1]
    hipotenusa = lados[2]
    # Verificar teorema de Pitágoras
    suma_catetos = cateto1**2 + cateto2**2
    cuadrado_hipotenusa = hipotenusa**2
    # Comparar
    return suma_catetos == cuadrado_hipotenusa


def formar_ternas(datos):
    """
    Forma todas las combinaciones de tres números (ternas).
    A partir de una lista de datos.
    """
    ternas = []
    n = len(datos)
    # Tres ciclos anidados para todas las combinaciones
    for i in range(n):  # Primer número
        for j in range(i + 1, n):  # Segundo número (después del primero)
            for k in range(j + 1, n):  # Tercer número (después del segundo)
                terna = (datos[i], datos[j], datos[k])
                ternas.append(terna)
    return ternas


print("DETECCIÓN DE TRIÁNGULOS RECTÁNGULOS")

# Pedir mínimo 3 datos positivos

datos = []

print("Ingrese números positivos (mínimo 3 para formar ternas)")
print("Escriba 'fin' para terminar de ingresar")

while True:
    entrada = input(f"Dato {len(datos) + 1}: ")

    # Terminar si escribe 'fin'
    if entrada.lower() == "fin":
        # Validar que tenga al menos 3 datos
        if len(datos) < 3:
            print(f"\nERROR: Solo ingresó {len(datos)} dato(s). "
                  f"Mínimo 3 requeridos.")
            print("Continúe ingresando...")
            continue
        else:
            break

    # Validar que sea número positivo
    try:
        numero = float(entrada)

        if numero > 0:
            datos.append(numero)
        else:
            print("  ✗ ERROR: Debe ser positivo (> 0)")

    except ValueError:
        print("  ✗ ERROR: Ingrese un número válido o 'fin'")

# FORMAR TERNAS Y ANALIZAR

print(f"Datos ingresados: {datos}")
print(f"Total de datos: {len(datos)}")

ternas = formar_ternas(datos)
cantidad_ternas = len(ternas)

print(f"Ternas formadas: {cantidad_ternas}")

if cantidad_ternas == 0:
    print("\nNo se pueden formar ternas con los datos ingresados.")
else:
    print(f"Ternas: {ternas}")
    print()

    # CICLO: Analizar cada terna

    contador_rectangulos = 0

    for i, (a, b, c) in enumerate(ternas, 1):
        # Verificar si es rectángulo
        if es_triangulo_rectangulo(a, b, c):
            print(f"Terna {i}: ({a}, {b}, {c}) → ✅ TRIÁNGULO RECTÁNGULO")
            contador_rectangulos += 1
        else:
            print(f"Terna {i}: ({a}, {b}, {c}) → No es rectángulo")

    # RESULTADOS FINALES

    print("RESULTADOS FINALES")
    print(f"\nTotal de ternas analizadas: {cantidad_ternas}")
    print(f"Triángulos rectángulos: {contador_rectangulos}")
