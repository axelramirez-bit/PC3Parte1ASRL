#ASRL E8
#CONDICIONALES EN PYTHON

#Solicitamos la contraseña
Contraseña = input("Introduce una contraseña para evaluacion: ")
#CAlculemos la longitud de ka contraseña
Longitud = len(Contraseña)
# Verificamoa si contiene numeros
ContieneNumeros = any(char.isdigit() for char in Contraseña)
# Vereificamos si tiene matusculas
ContieneMayusculas = any(char.isupper() for char in Contraseña)
#Evaluamos la seguridad de la contraseña
if Longitud >= 12 and ContieneNumeros and ContieneMayusculas:
    print("Contraseña fuerte.")
elif Longitud >= 8 and (ContieneNumeros or ContieneMayusculas):
    print("Contrasela Moderada. Recomendado mejorar.")
else:
    print("contraseña Debil. Cambiar inmediatamente.")
# Mostramos detalles
print("Longitud de la contraseña",Longitud)
print("¿Contien numeros?", ContieneNumeros)
print("¿Contien mayusculas?", ContieneMayusculas)
