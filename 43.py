total = 0
while total <= 100000
try :
    abono = float(input("Ingrese la cantidad a abonar"))

    if abono < 0 :
        print ("No se permiten cantidades negativas, Intenta de nuevo")
        continue

    total += abono
    print (f"Total acumulado {total}")

except ValueError :
    print ("Entrada invalida. Debes ibgresa un numero")
print ("La suma total ha superado los 100000")