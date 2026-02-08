# Dataset original (grados Celsius)
lecturas_celsius = [0.0, 20.5, 30.0, 37.5, -5.0]

# Aqui estamos por el camino avanzado (Enfoque Senior: List Comprehension).
# Creamos una nueva lista aplicando la fórmula a cada elemento 'c'
lecturas_fahrenheit = [(c * 9/5) + 32 for c in lecturas_celsius]

# Se muestran los resultados para verificar la inmutabilidad
print(f"Dataset Original (C):   {lecturas_celsius}")
print(f"Dataset Procesado (F): {lecturas_fahrenheit}")

# Verificación de un solo valor para el reporte.
print(f"\nReporte: Una lectura de {lecturas_celsius[1]}°C equivale a {lecturas_fahrenheit[1]}°F")