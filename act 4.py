energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_veces = 0

while True:
    nombre = input("Introduzca el nombre del agente: ")
    if nombre.isalpha():
        break
    print("Error: sólo letras.")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:

    print(f"Energia: {energia}")
    print(f"Tiempo: {tiempo}")
    print(f"Cerraduras abiertas: {cerraduras_abiertas}")

    print(f"1 - Forzar cerradura")
    print(f"2 - Hackear panel")
    print(f"3 - Descansar")

    opcion = input("Opción: ")

    if not opcion.isdigit():
        print("Error. Introduzca un número válido.")
        continue
    elif int(opcion) < 1 or int(opcion) > 3:
        print("Error. Elegí un número del 1 al 3: ")
        continue
    elif int(opcion) == 1:
        energia -= 20
        tiempo -= 2
        forzar_veces += 1
        if forzar_veces == 3:
            print("La cerradura se trabó. Alarma activada.")
            alarma = True
            continue
        elif energia < 40:
            print("Riesgo de alarma. Elegí un número del 1 al 3: ")
            numero = input("")
            if not numero.isdigit():
                print("Error. Elegí un número del 1 al 3: ")
                continue
            if int(numero) == 3:
                print("Se activó la alarma.")
                alarma = True
                continue
            elif int(numero) < 1 or int(numero) > 3:
                print("Error. Elegí un número del 1 al 3: ")
                continue
            else:
                cerraduras_abiertas += 1
                print("Abriste una cerradura")
                continue
        else:
            cerraduras_abiertas += 1
            print("Abriste una cerradura")
    elif int(opcion) == 2:
        energia -= 10
        tiempo -= 3
        forzar_veces = 0
        for x in range(1, 5):
            print("Hackeando...")
            codigo_parcial += "A"
            print(codigo_parcial)
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("Se abrió una cerradura mediante hackeo.")
    elif int(opcion) == 3:
        energia += 15
        tiempo -= 1
        forzar_veces = 0
        if energia > 100:
            energia = 100
        elif alarma:
            energia -= 10
            print("La alarma consume energía extra")
        print("Has descansado.")
if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("DERROTA (bloqueo)")
if cerraduras_abiertas == 3:
        print("VICTORIA")
elif energia <= 0 or tiempo <= 0:
        print("DERROTA")






