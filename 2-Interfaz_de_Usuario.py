# Se solicita el nombre del usuario
nombre = input("Por favor, introduce tu nombre: ")

# Luego se solicita el cargo del usuario
cargo = input("Introduce tu cargo (ej. Analista): ")

# Y se imprime el mensaje usando f-strings para insertar las variables
print(f"Acceso concedido: Bienvenido, {nombre}, al sistema de {cargo}")