def es_numero_perfecto(numero):
    # Paso 1: Inicializar el acumulador.
    suma_divisores = 0
    
    # Casos especiales: números menores a 1 no pueden ser perfectos.
    if numero <= 0:
        return False

    # Paso 2: El bucle for para encontrar divisores
    # range(1, numero) va desde 1 hasta numero - 1
    for i in range(1, numero):
        if numero % i == 0:
            # Si es divisor, lo sumamos al acumulador.
            suma_divisores += i
    
    # Paso 3: Comprobación final.
    return suma_divisores == numero

# --- Pruebas del algoritmo ---
test_numbers = [6, 12, 28, 496, 8128]

for n in test_numbers:
    if es_numero_perfecto(n):
        print(f"✅ El número {n} es perfecto.")
    else:
        print(f"❌ El número {n} NO es perfecto.")