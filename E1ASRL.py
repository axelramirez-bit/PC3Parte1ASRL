#ASRL E1
#CONDICIONALES EN PYTHON

#tEMPERATURA al usuario
Temperatura = float(input("Introduce la temperatura actual en grados Celsius: "))

if Temperatura >35:
    print("Alerta: Calor extremo")
elif Temperatura >= 26:
    print("Hace calor")
elif Temperatura >= 16:
    print("Clima agradable")
elif Temperatura >= 6:
    print("Hace frio")
else:
    print("Alerta: Frio extremo")