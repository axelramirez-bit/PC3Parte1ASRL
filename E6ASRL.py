#ASRL E6
#CONDICIONALES EN PYTHON
#Programa para diagnóstico rapido de cmputadora
#Solicitamos al usuario si la computadora enciende
Encendido =input("¿La computadora enciende? (si/no):")
#Solicitamos al usuario si se escucha algun pitido al encender
Pitido =input("¿Escuchas algun pitido al encender? (si/no):")
#Solicitamos al usuario si el monitor muestra imagen
Imagen =input("¿El monitor nuestra imagen? (si/no):")

#Evaluamos si la computadora no enciende
if Encendido == "no":
    print("Diagnostico:Verificar conexion electrica o fuente de poder.")
#Si enciende
else:
    # Evaluamos si hay pitidos
    if Pitido == "si":
        print("Diagnostico: Problema de hardware detectado (memoria RAM, tarjerta madre).")
    else:
        # Evaluamos si hay hay imagen
        if Imagen == "no" :
            print("Diagnostico: Revisar cnecion dek monitor o tarjeta de video")
        else:
            print("Diagnostico: LA computadora parece encender correctamente")
