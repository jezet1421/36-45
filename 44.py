def calculadora():
    print("Calculadora basica")
  print("operaciones disponibles")
    print("1 suma (+)")
    print("2 resta (-)")
    print("3 multiplicacion (*)")
    print("4 division (/)")
    print("5 exponente (**)")
    print("6 modulo (mod)")  
    operacion = input("Elige una operacion (1-7)").strip()
    try:
        num1 = float(input("Ingrese el primero numero"))
        num2 = float(input("Ingrese el segundo numero"))
    except ValueError :
        print ("Entrada invalida. Debes ingresar numeros")
        continue
    if : 
    num1 =operacion == "1" or operacion == "+":
    resultado = num1 + num2 
    signo = "+"
elif operacion == "2" or operacion == "-":
resultado = num1 - num2
signo = "-"
elif operacion == "3" or operacion == "*"
resultado = num1 * num2
signo = "*"
elif operacion == "4" or operacion == "/"
if num2 == 0 :
    print("No se puede dividir entre 0")
    continue 
resultado = num1/num2
signo = "/"
elif operacion == "5" or operacion == "**"
resultado = num1 ** num2 
elif operacion == "6" or operacion == "mod"
resultado = num1 % num2
signo = "%"
else:
print ("Operacion invalida. Intenta de nuevo")
continue
print(f"Resultado : {num1} {signo} {num2} = {resultado}")
continuar = input ("Deseas realizar otra operacion? (si/no)").strip().lower()
if continuar not in ("si")
break
calculadora()