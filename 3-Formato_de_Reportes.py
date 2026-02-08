# Primero se define o solicitan los datos (se usa input para que sea dinámico)
producto = input("Nombre del producto: ")
cantidad = int(input("Cantidad vendida: "))
precio = float(input("Precio unitario: "))

# Y se imprime el reporte en una sola línea usando f-strings
print(f"Venta de {producto}: {cantidad} unidades a un precio de ${precio} cada una")