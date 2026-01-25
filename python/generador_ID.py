# Generador de id de python 
from random import randint

print("*** Sistema de generador de ID unico ***")

Nombre = input("Cual es tu nombre? ")

Nombre_2 = Nombre[0:2].upper()

Apellido = input("Cual es tu apellido? ")

Apellido_2 = Apellido[0:2].upper()

Anio_nacimiento = input("En que año naciste? ")

Anio_2 = Anio_nacimiento[2:4].upper()

# Generar un valor de 4 digitos aleatorio
aleatorio = randint(0, 9999)

# Generar el ID unico
identificacion  = f"{Nombre_2}{Apellido_2}{Anio_2}{aleatorio}"


print(f""" Hola {Nombre}, habitante de guadalajara 
      Tu numero de identificacion (ID) generado por el sistema es: 
      {identificacion} 
      Felicidades!""")