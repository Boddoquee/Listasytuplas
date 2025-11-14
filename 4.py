# play list =====================
import random

playlist = ["lobo hombre en paris", "mojabi", "doma", "loba", "verdis quo"]
random.shuffle(playlist)

print("tu cancion aleatoria es:")
for cancion in playlist:
    print(cancion)

# lista ingredientes===================
ingredientes = ["agua", "sal", "gremolata", "limon", "aceitunas"]
no_aceptables = ["sal", "gremolata", "aceitunas"]
ingredientes = [i for i in ingredientes if i not in no_aceptables]

print("los ingredientes aceptables:")
for i in ingredientes:
    print("*", i)

# Saltos ===============================
lista = ["tu", "yo", "nosotros", "juntos", "aveces"]
nueva_lista = lista[::2]

print("la nueva lista es:")
for elemento in nueva_lista:
    print(elemento)

# Eliminar y duplicados=====================
numeros = (1, 2, 3, 4, 5, 5, 4, 3, 2, 1)
new_list = list(set(numeros))
print("la lista sin duplicados es:")
for i in new_list:
    print(i)

# =============================================
