#### Ejercicio 1 ######
user=input("Ingrese los datos por favor: ")
separador=user.split("|")
nombre=separador[0]
peso=float(separador[1])
luna=peso/6.04
mercurio=peso/2.64
saturno=peso*10.44
print(f"Hola {nombre}")
print(f"Su pero en la tierra es {peso}kg ")
print(f"Su pero en la luna es {luna}kg")
print(f"Su pero en mercurio es {mercurio}kg")
print(f"Su pero en saturno es {saturno}kg")

