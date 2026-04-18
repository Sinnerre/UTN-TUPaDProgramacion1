print("Hola usuario!")

while True:

    operador = input("Nombre del operador: ")

    if operador.isalpha():
        break

    print("Error: solo letras")

lunes1 = "libre"
lunes2 = "libre"
lunes3 = "libre"
lunes4 = "libre"

martes1 = "libre"
martes2 = "libre"
martes3 = "libre"

while True:

    print("1- Reservar turno, 2- Cancelar turno, 3- Ver agenda del día, 4- Ver resumen general, 5- Cerrar sistema.")
    opcion = input("")
    if not opcion.isdigit():
        print("Error. Inserte un número válido.")
        continue
    elif int(opcion) < 1 or int(opcion) > 5:
        print("Error. Inserte un valor válido.")
        continue
    elif int(opcion) == 1:
        print("Elige un dia: 1- Lunes, 2- Martes.")
        dia = input("")
        if not dia.isdigit():
             print("Error. Inserte un número válido.")
             continue
        elif int(dia) < 1 or int(dia) > 2:
            print("Error. Inserte un valor válido.")
            continue
        elif int(dia) == 1:
            nombre = input("Nombre del paciente: ")
            if not nombre.isalpha():
                print("Error. Inserte un nombre válido.")
                continue
            if nombre == lunes1 or nombre == lunes2 or nombre == lunes3 or nombre == lunes4:
                print("Este paciente ya tiene turno en la fecha.")
                continue
            if lunes1 == "libre":
                    lunes1 = nombre
            elif lunes2 == "libre":
                    lunes2 = nombre
            elif lunes3 == "libre":
                    lunes3 = nombre
            elif lunes4 == "libre":
                    lunes4 = nombre
            else:
                print("no hay turnos libres.")
                continue
        elif int(dia) == 2:
            nombre = input("Nombre del paciente: ")
            if not nombre.isalpha():
                print("Error. Inserte un nombre válido.")
                continue
            if nombre == martes1 or nombre == martes2 or nombre == martes3:
                print("Este paciente ya tiene turno en la fecha.")
                continue
            if martes1 == "libre":
                martes1 = nombre
            elif martes2 == "libre":
                martes2 = nombre
            elif martes3 == "libre":
                martes3 = nombre
            else:
                print("no hay turnos libres.")
                continue
    elif int(opcion) == 2:
        print("Elige un dia: 1- Lunes, 2- Martes.")
        dia2 = input("")
        if not dia2.isdigit():
             print("Error. Inserte un número válido.")
             continue
        elif int(dia2) < 1 or int(dia2) > 2:
            print("Error. Inserte un valor válido.")
            continue
        elif int(dia2) == 1:
            nombre = input("Nombre del paciente: ")
            if not nombre.isalpha():
                print("Error. Inserte un nombre válido.")
                continue
            if nombre == lunes1:
                 lunes1 = "libre"
                 continue
            elif nombre == lunes2:
                 lunes2 = "libre"
                 continue
            elif nombre == lunes3:
                 lunes3 = "libre"
                 continue
            elif nombre == lunes4:
                 lunes4 = "libre"
                 continue
            else:
                print("Este paciente no tenía turno.")
        elif int(dia2) == 1:
            nombre = input("Nombre del paciente: ")
            if not nombre.isalpha():
                print("Error. Inserte un nombre válido.")
                continue
            if nombre == martes1:
                 martes1 = "libre"
                 continue
            elif nombre == martes2:
                 martes2 = "libre"
                 continue
            elif nombre == martes3:
                 martes3 = "libre"
                 continue
            else:
                print("Este paciente no tenía turno.")
    elif int(opcion) == 3:
        print("Elige un dia: 1- Lunes, 2- Martes.")
        dia3 = input("")
        if not dia3.isdigit():
            print("Error. Inserte un número válido.")
            continue
        elif int(dia3) == 1:
            print(f"Turno 1: {lunes1}")
            print(f"Turno 2: {lunes2}")
            print(f"Turno 3: {lunes3}")
            print(f"Turno 4: {lunes4}")
        elif int(dia3) == 2:
             print(f"Turno 1: {martes1}")
             print(f"Turno 2: {martes2}")
             print(f"Turno 3: {martes3}")
        else:
             print("Error. Inserte un valor válido.")
             continue
    elif int(opcion) == 4:
        ocupados_lunes = 0
        ocupados_martes = 0
        if lunes1 != "libre":
            ocupados_lunes += 1

        if lunes2 != "libre":
            ocupados_lunes += 1

        if lunes3 != "libre":
            ocupados_lunes += 1

        if lunes4 != "libre":
            ocupados_lunes += 1

        if martes1 != "libre":
            ocupados_martes += 1

        if martes2 != "libre":
            ocupados_martes += 1

        if martes3 != "libre":
            ocupados_martes += 1


        print("Lunes:")
        print("Ocupados:", ocupados_lunes)
        print("Libres:", 4 - ocupados_lunes)


        print("Martes:")
        print("Ocupados:", ocupados_martes)
        print("Libres:", 3 - ocupados_martes)
        if ocupados_lunes > ocupados_martes:
            print("El día con más turnos es Lunes")

        elif ocupados_martes > ocupados_lunes:
            print("El día con más turnos es Martes")

        else:
            print("Hay empate en cantidad de turnos")
    elif int(opcion) == 5:
        break