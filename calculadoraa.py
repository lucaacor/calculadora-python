print("calculadora")

primer_numero=float(input("ingrese primer numero"))

segundo_numero=float(input("ingrese su segundo numero"))

print("MENU")
opcion = input("Elija una opcion:1-suma, 2-resta, 3-division, 4-multiplicacion:")
if opcion == "1":
    print("Resultado:", primer_numero + segundo_numero)

elif opcion == "2":
    print("Resultado:", primer_numero - segundo_numero)

elif opcion == "3":
    if segundo_numero == 0:
        print("No se puede dividir por 0")
    else:
        print("Resultado:", primer_numero / segundo_numero)

elif opcion == "4":
    print("Resultado:", primer_numero * segundo_numero)

else:
    print("Opción inválida") 