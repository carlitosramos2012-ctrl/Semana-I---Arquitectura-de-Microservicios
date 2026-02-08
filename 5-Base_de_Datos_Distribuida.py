# Se solicita el ID único N y se convierte a entero (int)
n = int(input("Introduce el ID único del registro: "))

# Luego se evalua la paridad del ID.
# Para esto, el operador % devuelve el residuo de la división entre 2.
if n % 2 == 0:
    # Si el residuo es 0, el número es par.
    print("Servidor A")
else:
    # Si el residuo no es 0, el número es impar.
    print("Servidor B")