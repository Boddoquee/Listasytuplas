# 1. lista de compras básica
lista_compras = ["arroz", "leche", "huevos", "pan", "aceite"]
print(lista_compras)

# 2. modificar tu pedido
comidas = ["pizza", "hamburguesa", "pasta", "tacos"]
comidas[1] = "sushi"
print(comidas)

# 3. agregar y quitar invitados
invitados = ["ana", "luis", "carlos"]
invitados.append("maría")
invitados.append("pedro")
invitados.remove("luis")
print(invitados)

# 4. lista inversa
colores = ["rojo", "azul", "verde", "amarillo", "negro"]
colores.reverse()
print(colores)

# 5. contando animales
animales = ["perro", "gato", "conejo", "pez"]
print(len(animales))

# 6. duplicados fuera
numeros = [1, 2, 2, 3, 4, 4, 5]
sin_duplicados = set(numeros)
print(sin_duplicados)

# 7. números al cuadrado
nums = [1, 2, 3, 4, 5]
cuadrados = [n * n for n in nums]
print(cuadrados)

# 8. lista combinada
frutas = ["manzana", "pera", "banano"]
verduras = ["zanahoria", "lechuga"]
lista_total = frutas + verduras
print(lista_total)

# 9. eliminar por condición
numeros2 = [1, 3, 5, 7, 2, 8]
mayores_que_5 = [n for n in numeros2 if n >= 5]
print(mayores_que_5)

# 10. simulación de inventario
inventario = ["camisa", "pantalón", "zapatos"]
nuevo = input("agrega un producto: ")
inventario.append(nuevo)
quitar = input("elimina un producto: ")
if quitar in inventario:
    inventario.remove(quitar)
print(inventario)

# ejercicios con tuplas

# 1. tupla de coordenadas
punto = (5, 10)
print(punto)

# 2. datos de una persona
persona = ("juan", 25, "bogotá")
print("nombre:", persona[0])
print("edad:", persona[1])
print("ciudad:", persona[2])

# 3. desempaquetando frutas
frutas = ("manzana", "pera", "banano")
a, b, c = frutas
print(a)
print(b)
print(c)

# 4. no se puede cambiar
tupla_fija = (1, 2, 3) #esto daria error por que las tuplas no se pueden modificar

# 5. concatenar tuplas
t1 = (1, 2, 3)
t2 = (4, 5, 6)
t3 = t1 + t2
print(t3)

# 6. tupla repetida
t = ("hola",)
print(t * 3)

# 7. máximo y mínimo
numeros_tupla = (3, 7, 1, 9, 4)
print(max(numeros_tupla))
print(min(numeros_tupla))

# 8. convertir lista a tupla
lista = ["rojo", "verde", "azul"]
tupla_colores = tuple(lista)
print(tupla_colores)

# 9. buscar elemento
animales_tupla = ("perro", "gato", "pez")
print("gato" in animales_tupla)

# 10. índice de un elemento
numeros_tupla2 = (10, 20, 30, 40)
print(numeros_tupla2.index(30))