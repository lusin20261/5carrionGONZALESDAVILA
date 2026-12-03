print("======================")
print("    MI CALCULADORA    ")
print("======================")

while True:
    print("")
    print("¿Qué operación deseas realizar?")
    print("1. Sumar") 
    print("2. Restar")
    print("3. multiplicación")
    print("4. division") 
    print("5. potencia")
    print("6. radicacion")
    print("7. salir")
    opcion = input("Elige una opción")

    if opcion == "1":
        num1 = input("Ingresa el primer número")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número")
        num2 = int(num2)
        print("El resultado de la suma es:", num1 + num2)

    elif opcion == "2":
        num1 = input("Ingresa el primer número:")
        num1 = int(num1)
        num2 = input("Ingresa el primer número:")
        num2 = int(num2)
        print("El resultado de la resta", num1-num2)
    elif opcion == "3":
        num1 = input("Ingresa el primer número:")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número:")
        num2 = int(num2)
        print("El resultado de la multiplicación:", num1*num2)
    elif opcion == "4":
        num1 = input("Ingresa el primer número:")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número:")
        num2 = int(num2)
        print("El resultado de la división", num1/num2)
    elif opcion == "5":
        num1 = input("Ingresa el primer número:")
        num1 = int(num1)
        num2 = input("Ingresa el segunda número:")
        num2 = int(num2)
        print("El resultado de la potencia", num1**num2)
    elif opcion == "6":
        num1 = input("Ingresa el primer número:")
        num1 = int(num1)
        num2 = input("Ingresa el sgundo número:")
        num2 = int(num2)
        print("El resultado de la radicacion", num1**(1/num2) )
    elif opcion == "7":
        print("¡Gracias por usar la calculadora!")
        break



    else:
        print("Opción incorrecta. Intenta nuevamente.")



        print("==============================")
        print("       ¡HASTA PRONTO!         ")
        print("==============================")
