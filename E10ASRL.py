#ASRL E10
#CONDICIONALES EN PYTHON

#Solicitamos el nombre del empleado
Nombre = input("Introduce tu combre: ")
#Solicitamos el Proyectos del empleado
Proyectos = int(input("¿Cuantos proyectos completastes este año?: "))
#Solicitamos el Curos del empleado
Curos = int(input("¿Cuantos cursos de formacion completasye este año?: "))
#Solicitamos el Reconocimiento del empleado
Reconocimiento = input("¿Recibistes un reconocimiento oficial? (si/no) : ")
#Evaluamos
if Proyectos >= 5 and Curos>=3 and Reconocimiento== "si":
    print(Nombre,", Felicidades eres elegible para el bono maximno")
elif Proyectos >= 3 and Curos>=2 :
    print(Nombre,", Eres elegible para un bono estandar")
elif Proyectos >= 1:
    print(Nombre,", Recibiras un bono de participacion.")
else:
    print(Nombre,"No calificas para el bono de este año")