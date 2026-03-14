from datetime import date 

print(date.today())

while True:
    print("Menu de opciones")
    print("1. Ingresa tu nombre")
    print("2. Suma dos numeros")
    print("3. Quieres saber la fecha de hoy?")
    print("4. Salir")
    opcion = int(input("Elija una opción"))
    if opcion == 1:
        print("Eligio opcion 1")
    elif opcion == 2:
        print("Eligio opcion 2")
    elif opcion == 3:
        print("Eligio opcion 3")
    elif opcion == 4:
        break
    else:
        print("Oye elige una opcion valida")