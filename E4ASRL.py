#ASRL E4
#CONDICIONALES EN PYTHON

#Solicitamo la estatura del visitante
Estatura = float(input("Introduce tu estatura en metros: "))

if Estatura >= 1.30:
    print("Puedes subir solo a la montaña rusa.")
elif Estatura >= 1.20:
    print("Puedes subir con un acompañante afulto.")
else:
    print("No puedes subir a la montaña rusa.")