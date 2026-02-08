# Se solicita el método de pago.
print("--- Procesador de Pagos Seguro ---")
metodo = input("Seleccione método (Pago Móvil / Tarjeta): ").strip().lower()

# Luego se solicita la clave o número de validación.
clave = input("Ingrese su número de validación: ")

# Este es el flujo de validación con estructuras anidadas y lógica booleana.
if metodo == "pago móvil" or metodo == "pago movil":
    # Validación para Pago Móvil: 8 dígitos y solo números.
    if len(clave) == 8 and clave.isdigit():
        print("✅ Transacción Exitosa: Pago Móvil validado.")
    else:
        print("❌ Error: El Pago Móvil debe tener 8 dígitos numéricos.")

elif metodo == "tarjeta":
    # Validación para Tarjeta: 16 dígitos y solo números.
    if len(clave) == 16 and clave.isdigit():
        print("✅ Transacción Exitosa: Tarjeta validada.")
    else:
        print("❌ Error: La Tarjeta debe tener 16 dígitos numéricos.")

else:
    print("⚠️ Método de pago no reconocido. Intente de nuevo.")