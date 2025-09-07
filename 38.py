while True : 
    try :
        numero = int(input("Ingrese un numero entero entre 1 y 5"))
        if 1<= numero<= 5 :
            print(f"El numero ingresado es validdo")
            break
else :
    print ("El numero no esta en el rango, intenta de nuevo")
except ValueError :
print ("Entrada invalida, deseas ingresar otro numero?")