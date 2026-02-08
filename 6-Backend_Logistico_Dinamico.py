# Se solicitan los datos al usuario.
print("--- Sistema de Cotización Logística ---")
vehiculo = input("Seleccione tipo de vehículo (Pickup, Gandola, Mudanza): ").capitalize()
distancia = float(input("Ingrese la distancia a recorrer (en km): "))

# Se define el precio base usando match-case.
match vehiculo:
    case "Pickup":
        precio_base = 6.0
    case "Gandola":
        precio_base = 7.0
    case "Mudanza":
        precio_base = 10.0
    case _:
        precio_base = None
        print("Error: Vehículo no reconocido.")

# Si el vehículo fue válido, se calcula y muestra el reporte.
if precio_base is not None:
    costo_distancia = distancia * 1.50
    total = precio_base + costo_distancia

# Y se imprime el resultado, junto con un diseño de lineas.
    print("\n" + "="*30)
    print("REPORTE DE FACTURACIÓN")
    print("="*30)
    print(f"Vehículo seleccionado: {vehiculo}")
    print(f"Distancia: {distancia} km")
    print("-" *30)
    print(f"Precio Base: ${precio_base:.2f}")
    print(f"Costo por Distancia: ${costo_distancia:.2f}")
    print(f"Monto Total: ${total:.2f}")
    print("="*30)