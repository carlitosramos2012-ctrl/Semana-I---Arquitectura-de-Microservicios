def is_vowel_pattern(char: str) -> bool:
    """
    Identifica si un carácter es una vocal.
    Utiliza normalización de caja y búsqueda en conjunto (Set) para O(1) complexity.
    """
    # Definición del conjunto de búsqueda (se usa un set para mayor velocidad).
    VOCALES = {'a', 'e', 'i', 'o', 'u'}
    
    # Normalización y Validación:
    # .lower() maneja la insensibilidad a mayúsculas.
    # .strip() elimina espacios accidentales.
    target = char.lower().strip()
    
    #Verificación de integridad: asegurar que es un solo carácter.
    if len(target) != 1:
        return False
        
    # El operador 'in' busca en el conjunto de forma eficiente.
    return target in VOCALES

# --- Implementación del script ---
entrada = input("Ingrese el carácter a analizar: ")

if is_vowel_pattern(entrada):
    print(f"✅ Coincidencia detectada: '{entrada}' es una vocal.")
else:
    print(f"❌ No hay coincidencia: '{entrada}' no es una vocal.")