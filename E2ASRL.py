#ASRL E2
#CONDICIONALES EN PYTHON

#solicitamos la posición obtenida
Posicion = int(input("¿Que posicion obtuviste en la competencia?  "))

if Posicion ==1:
    print("¡Felicidades, ganastes la medalla de oro!")
elif Posicion == 2:
        print("¡Bien hecho! Medalla de plata")
elif Posicion == 3:
        print("¡Buen esfuerzo! Medalla de bronze")
else:
        print("Gracias por participar")