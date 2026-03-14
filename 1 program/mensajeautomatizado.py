from datetime import date

fechaHoy = date.today()
#print (date.today())
usuario = "Usuario sin nombre"

while True:
    print("MENÚ DE OPCIONES")
    print("1. Ingresa tu nombre")
    print("2. Suma dos numeros")
    print("3. ¿Quieres saber la fecha de hoy?")
    print("4. Salir")
    opcion = int(input ("Elija una opción"))
    if opcion == 1:
        usuario = input("Ingresa tu nombre: ")
        print("Hola" ,usuario,"bienvenido")
    elif opcion == 2:
        numero1 = float(input("Ingrese el primer número"))
        numero2 = float(input("Ingrese el segundo número"))
        resultado = numero1 + numero2
        print(usuario, "el resultado es:",resultado)
    elif opcion == 3:
        print(usuario,"La fecha es: ",fechaHoy)
    elif opcion == 4:
            break
    else:
        print("Elije una opción valida")