#ASRL E7
#CONDICIONALES EN PYTHON

#Solicitamos los años de experencia
AñosExperencia = int(input("Introduce tus años de experencia en programación: "))
#Solicitamos el tipo de tegnologia preferida
Tegnologia = input("¿Prefieres trabajar en (backend/frontend/fullstack)? ").lower()
#Ecaluamos si el desarrollador es senior (5 o mas)
if AñosExperencia >= 5:
    Senior = True
else:
    Senior = False
#Evaluamos la tegnologia y la exerencia para asignar proyecto
if Tegnologia =="backend" and Senior:
    print("Protecto asignado: Microservicios para banca digital.")
elif Tegnologia =="frontend" and Senior:
    print("Protecto asignado: Plataforma de vebtas en tiempo real.")
elif Tegnologia =="fullstack" and Senior:
    print("Protecto asignado: Sistemas ERO completo")
elif Tegnologia == "backend" and not Senior:
    print("Protecto asignado: APIs basicas para e-commerce.")
elif Tegnologia =="backend" and not Senior:
    print("Protecto asignado: Diseño de landing pages.")
elif Tegnologia == "backend" and not Senior:
    print("Protecto asignado:Modulo de autentificacion de usuarios.")
else:
    print("ERROR: TEGNOLOGIA INGRESADA NO RECONOCIDA")