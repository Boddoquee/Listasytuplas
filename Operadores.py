n1=2
n2=7 
suma=n1+n2
print("suma de n1 + n2 es:", suma)


#================================================================
n1=3
n2=7 
n3=6
promedio=(n1+n2+n3)/3 
print("promedio de n1+n2+ n3 es:", promedio)

#=================================================================
n1=9
n2=6 
residuo=n1%n2
division=n1//n2
print(f"division de {n1} // {n2} es:", division)
print(f"residuo de {n1} % {n2} es:", residuo)

#=================================================================
n1=8
n2=2
mayor_que=n1>n2
menorque=n1<n2
print(f"{n1} es mayor que {n2}:, {mayor_que}")
print(f"{n1} es menor que {n2}:, {menorque}")

#=================================================================
calificacion=85
calificacion_2=25
aprobado=calificacion>=30
aprobado_2=calificacion_2>=30

print("¿El estudiante está aprobado?", aprobado)
print("¿El estudiante está aprobado?", aprobado_2)

#=================================================================
secuencia=[1,2,3,4,5]
par= secuencia[1] % 2 == 0
impar= secuencia[0] % 2 != 0

print("El número", secuencia[1], "es par:", par)
print("El número", secuencia[0], "es impar:", impar)

#=================================================================
eddad=int(input("Ingrese la edad: "))
if eddad <= eddad <=30:
    print("estas en el rango de 18 a 30 años")
else:
    print("no estas en el rango de 18 a 30 años")   

#=================================================================
import random
climas=['soleado', 'lluvioso', 'nublado', 'ventoso', 'nevado']
clima_actual=random.choice(climas)
 
print("El clima actual es:", clima_actual)

#==================================================================
contador=0
for i in range(5):
    contador+=1
print("El contador vale:", contador)

#==================================================================
numero=100
contador=0
limite=3

while contador<limite:
    numero/=2
    print(f"{contador+1} contador:", numero)
    contador+=1

#==================================================================
numero=19

print("izquierda:", numero<<2)
print("derecha:", numero>>2)











