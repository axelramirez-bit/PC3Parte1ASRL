#ASRL E3
#CONDICIONALES EN PYTHON

#Solicitamo el monto de compra
Compra = float(input("Introduce el total de tu compra en quetzales: "))
if Compra > 500:
    Descuento = Compra * 0.20
elif Compra >= 300:
    Descuento = Compra* 0.15
elif Compra >= 100:
    Descuento = Compra* 0.10
else:
    Descuento = 0
Total_Pagar = Compra-Descuento
print("Total antes del descuento: Q",Compra)
print("Descuento aplicado: Q",Descuento)
print("Total a pagar: Q",Total_Pagar)
