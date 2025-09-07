while True :
    capital = float(input("Ingrese el capital inicial (c)"))
    tasa = float(input("Ingrese la tasade interes (en %)"))
    periodos = int(input("Ingrese elnumero de periodos (n)"))
    i = tasa / 100
    monto = capital * (1 + i)**periodos
    print (f"El monto final (m) es : {monto}")
    respuesta = input("Desea hacer otro calcaulo? (si/no)")
    if respuesta not in ("si")
    print ("Programa terminado")
    break