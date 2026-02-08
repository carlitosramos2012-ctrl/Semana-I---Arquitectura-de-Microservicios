# Aqui se solicita el precio de venta y se convierte a float:
precio_venta = float(input("Introduce el Precio de Venta: "))

# Se solicita el costo de fabricacion y se convierte en float:
costo_fabricacion = float(input("Introduce el Costo de Fabricación: "))

# Luego se calcula la ganancia neta (Precio - Costo)
ganancia_neta = precio_venta - costo_fabricacion

# Y por ultimo, se muestra el resultado en pantalla
print("La ganancia neta del producto es:", ganancia_neta)