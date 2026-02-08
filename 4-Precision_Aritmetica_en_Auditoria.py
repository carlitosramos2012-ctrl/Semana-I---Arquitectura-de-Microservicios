# Esto es la definicion de las variables de entrada (3 variables)
base = 10.0
ajuste = 5.0
divisor = 4.0

# Expresión aritmética con: 1 exponente, 1 multiplicación, 1 división, 1 suma y 1 resta
# La lógica es: 10^2 + (5 * 1 / 4) - 1.0 = 100 + 1.25 - 1.0 = 100.25
resultado = (base ** 2) + (ajuste * 1.0) / divisor - 1.0

# Se muestra el resultado y el tipo de dato para auditoría
print(f"Resultado del análisis: {resultado}")
print(f"Tipo de dato: {type(resultado)}")