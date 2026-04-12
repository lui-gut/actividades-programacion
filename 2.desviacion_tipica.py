#CALCULO DE DESVIACIÓN TÍPICA

print("CÁLCULO DE DESVIACIÓN TÍPICA")
print("Ingrese los datos positivos (escriba 'fin' para terminar):")
print()

# CICLO: Pedir datos hasta que escriba 'fin'

datos = []  # Lista vacía para guardar los datos

while True:
    entrada = input("Valor (o 'fin' para terminar): ")
    
    # Si escribe 'fin', salir del ciclo
    if entrada.lower() == "fin":
        break
    
    # Intentar convertir a número
    try:
        valor = float(entrada)
        
        # Validar que sea positivo
        if valor >= 0:
            datos.append(valor)  # Agregar a la lista
        else:
            print("ERROR: El valor debe ser positivo, intente de nuevo")
            
    except ValueError:
        print("ERROR: Ingrese un número válido")

# ==========================================
# VALIDACIÓN: ¿Cuántos datos ingresó?
# ==========================================

n = len(datos)  # Contar cuántos datos hay en la lista

print(f"\nCantidad de datos ingresados: {n}")

if n < 2:
    print("ERROR: Se necesitan al menos 2 datos para calcular desviación típica")
    print("Inicia de nuevo y asegúrate de ingresar al menos 2 valores positivos")
    
else:
    # CÁLCULO DE LA DESVIACIÓN TÍPICA
        
    # Paso 1: Calcular media
    suma = sum(datos)
    media = suma / n
    
    print(f"\nDatos: {datos}")
    print(f"Media: {round(media, 2)}")
    
    # Paso 2: Calcular suma de cuadrados de diferencias
    suma_cuadrados = 0
    
    for dato in datos:
        diferencia = dato - media
        cuadrado = diferencia ** 2
        suma_cuadrados += cuadrado
    
    # Paso 3: Calcular desviación
    varianza = suma_cuadrados / n
    desviacion = varianza ** 0.5
    
    # Mostrar resultado
    print(f"\nDesviación típica: {round(desviacion, 2)}")