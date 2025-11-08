#la cadena de caracteres se refiere a una serie de datos que ocupa un espacio
#ejemplo: A,1?;Jm = JUNTOS FORMAN CADENAS DE CARACTERES
# ::::::::::::::::::::::::::::::::::::::::::::::::
print("hola, Mundo") 
curso = "programacion uno"
#
print("su curso es:", curso)
#
institucion = "sena" #variable tipo texto
print("su curso es:",curso,"su institucion es:",institucion)
trimestre = 1 #variable tipo numero

#imprimir varias variables
print("su trimestre es", trimestre)
print(len(institucion))#el comando len sirve para contar la cantidad de caracteres de la variable declarada
print(len(curso))
#::::::::::::::::::::::::::::::::::::::::::::::::::

print(curso.upper())#comando upper sirve para pasar la cadena de texto en mayuscula
print(curso.lower())#comando lower sirve para pasar la cadena de texto en minuscula
#::::::::::::::::::::::::::::::::::::::::::::::::::

print(institucion[0])#los corchetes sirven para traer la posicion del caracter
print(institucion[1])
print(institucion[2])
print(institucion[3])
#::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

print(institucion[0:2])#los corchetes y los dos puntos traen un rango de la cadena de texto 
print(institucion[0:3])
#CONCATENAR
print((institucion +  "  " +curso).upper())
#COMPARAR VARIABLES
print(curso == institucion) #fALSO
print(institucion == institucion) #VERDADERO
print("analisis y desarrollo de sistemas". replace ("sistemas", "software")) #remplazar caracteres en la cadena de 
#:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
#crear correo, incial nombreS,  apellido, incical 2do apellido 


# 2. Convertir el nombre a mayúsculas
nombre = "marcela gozo"
print(nombre.upper())
# 3. Contar cuántas veces aparece la letra "a" en el texto
texto = "La casa está vacía"
contador = texto.lower().count('a')
contador_dos = texto.lower().count('á')
print(contador+contador_dos)

# 4. Mostrar la palabra repetida 5 veces, separada por espacios
palabra = "Python"
x = (palabra * 5)
print(x. replace ("n",  "n "))

for i in range(5):
    print(palabra, end=" ")

# 5. Mostrar la última letra de la cadena
mensaje = "Programación"
ultima_letra = mensaje[-1]

print(ultima_letra)

# 6. Mostrar la cadena al revés
cadena = "Hola Mundo"
reverso = cadena[::-1]

print(reverso)

for c in reversed(cadena):print(c, end='')

# 7. Reemplazar "Java" por "Python" en la frase
frace = "Me gusta Java"
reemplazo = frace.replace("Java", "python")

print(reemplazo)

import re
re.sub("Java","python",frace)

# 8. Mostrar solo los primeros 4 caracteres del título
titulo = "Introducción"
print(titulo[:4])

# 9. Contar cuántas palabras tiene la oración (separadas por espacios)
oracion = "Python es divertido"
palabras = oracion.split()
print(len(palabras))

# 10. Convertir la cadena a formato título → "El Señor De Los Anillos"
libro = "el señor de los anillos"
print(libro.title())


# 11. Quitar los espacios en blanco al inicio y al final del saludo
saludo = "   Hola mundo   "
print(saludo.strip())

# 12. Verificar si la cadena contiene solo letras (sin números ni símbolos)
codigo = "Python3"
print(codigo.isalpha())


# 13. Mostrar las iniciales del nombre completo → "C.A.G."
nombre_completo = "pedro peres pereira"
iniciales = ".".join([p[0].upper() for p in nombre_completo.split()]) + "."
print(iniciales)


# 14. Reemplazar las vocales con "_" (guion bajo)
frase = "Estoy aprendiendo Python"
for v in "aeiouAeiou":
    frase = frase.replace(v,"_")
    
# 15. Crear un nombre de usuario con las 2 primeras letras del nombre + 3 últimas del apellido, en minúsculas
nombre = "Armando"
apellido = "paredes"
usuario = (nombre[:2] + apellido[-3:]).lower()
print (usuario)

usuario = (nombre[:2] + apellido[-3:] + "23").lower()