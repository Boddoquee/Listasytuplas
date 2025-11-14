# ----------------------------------------------
# DICCIONARIOS Y SETS EN PYTHON - EXPLICACIÓN
# ----------------------------------------------

# DICCIONARIO:
# Un diccionario en Python es una colección no ordenada de elementos que se almacenan como pares clave-valor.
# Cada clave dentro del diccionario debe ser única, y se accede al valor a través de su clave.
# Los diccionarios se definen usando llaves {}, por ejemplo:
# persona = {"nombre": "Ana", "edad": 25}
# Son mutables (se pueden modificar), y muy útiles para representar objetos, registros, etc.
# CREAMOS UN DICCIONARIO QUE REPRESENTA UNA PERSONA
persona = {"id": 1, "nombre": "Ana", "edad": 25, "profesion": "Ingeniera"}
# imprimimos el diccionario completo
print("diccionrio completo", persona)

# ACCEDEMOS AL VALOR ESPECÍFICO USANDO CLAVE ESPECIFICA

print("nombre de la persona:", persona["edad"])  # mostrara "edad"

# MODIFICAMOS UN VALOR EXISTENTE
persona["edad"] = 31
print("edad actualizada:", persona["edad"])  # mostrara 31

# AÑADIMOS UNA NUEVA CLAVE-VALOR AL DICCIONARIO
persona["ciudad"] = "bogota"
print("diccionario nueva clave:", persona)
## Recordemos que el diccionario con un bucle for
for clave, valor in persona.items():
    print(f"clave: {clave} - > valor: {valor}")
