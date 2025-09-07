def calculadora ():
    while True : 
        print ("calculadora basica")
        print("operaciones disponibles")
        print("operaciones disponibles")  
        print("1 suma (+)")
        print("2 resta (-)")
        print("3 Multiplicacion (*)")
        print("4 division (/)")
        print("5 exponente (**)")
        print("6 modulo (mod)")

        operacion = input("Elige una operacion (1-7)").strip()

        repetir_operacion = True
        while repetir_operacion :
            try :
                num1 = float(input("Ingrese un numero"))
                num2 = float(inout("Ingrese otr numero"))
                except ValueError
print ("Entrada invalida debes ingresar numeros")
continue

if operacion == "1" or operacion == "+"
resultado = num1 + num2
signo = "+"
elif operacion =="2" or operacion == "-"
resultado = num1 - num2 
signo = "-"
elif operacion == "3" or operacion == "*"
resultado = num1 * num2
signo ="*"
elif operacion == "4" or operacion == "/"
if num2 == 0 :
    print("No se puede dividir entre 0")
    continue
resultado = num1 /num2
signo = "/"
elif operacion == "5" or opercacion == "**"
resultado = num1 ** num2 
signpo = "**"
elif operacion == "6" or operacion =="mod"
resultado == num1 % num2
signo = "mod"
print(f"Resultado {num1} {signo} {num2} = {resultado}")
resp_repetir = input("Deseas ingresar la misma operacion? (si/no)").strip().lower()
if resp_repetir not in ("Si")
resp_repetir = input("Deseas ralizar una operacion distinta? (si/no)").strip().lower()
if resp_repetir not in ("si")
print ("programa terminado")
break