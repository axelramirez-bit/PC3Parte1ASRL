#ASRL E9
#CONDICIONALES EN PYTHON

#Solicitamos el area del problema
Area = input("¿En que area es el problema? (software/hardware/red)").lower()
#Solicitamos la gravedad del problema
Gravedad = input("¿Que tan grave es el problema? (alta/media/baja)").lower()
#Clasificamos el ticket
if Area == "software" and Gravedad == "alta":
    print("Ticket; prioridad critica. Escalar a desarrolladorees senior")
elif Area == "software" and Gravedad == "media":
    print("Ticket; prioridad alta. Resolver en menos de 24 H ")
elif Area == "hardware" and Gravedad == "alta":
    print("Ticket; prioridad critica. Enjviar equipo de recuperacion")
elif Area == "hardware" and Gravedad == "media":
    print("Ticket; prioridad alta. Evaluacion remota")
elif Area == "red" and Gravedad == "alta":
    print("Ticket; prioridad critica. Escalar a adminiostradores de red. ")
elif Area == "red" and Gravedad == "media":
    print("Ticket; prioridad alta. Diagnostico inmediato")
else:
    print("Ticket:Prioridad normal. PRogramar revision en 48 H")