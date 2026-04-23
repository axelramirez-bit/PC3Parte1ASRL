#ASRL E5
#CONDICIONALES EN PYTHON

#Solicitamos la opcion elegida
Opcion = int(input("Elige el numero de la bebida que deseas: "))
if Opcion == 1:
    print("Has elegido Cafe.")
elif Opcion == 2:
    print("Has elegido Té.")
elif Opcion == 3:
    print("Has elegido Chocolate Caliente.")
else:
    print("Opcion no valida")