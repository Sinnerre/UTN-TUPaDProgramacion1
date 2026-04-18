print("Hola usuario!")
usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0
acceso = False
while intentos < 3:
    usuario = input("Ingrese su usuario: ") 
    clave = input("Ingrese su clave: ")
    if usuario != usuario_correcto or clave != clave_correcta:
        acceso = False
        print("Error: credenciales inválidas.")
        intentos += 1
    else:
        acceso = True
        print("Acceso concedido.")
        break
if not acceso:
    print("Cuenta bloqueada.")
    pass
else:
    while True:
        print("1 - Estado, 2 - Cambiar clave, 3 - Mensaje, 4 - Salir.")
        opcion = input("")
        if not opcion.isdigit():
            print("Error: ingrese un número válido.")
            continue
        elif int(opcion) < 1 or int(opcion) > 4:
            print("Error: opción fuera de rango.")
            continue
        elif int(opcion) == 1:
            print("Inscripto")
        elif int(opcion) == 2:
            nueva = input("Nueva clave: ")
            confirmar = input("Confirmar clave: ")

            if len(nueva) < 6:
                print("Error: mínimo 6 caracteres.")

            elif nueva != confirmar:
                print("Error: las claves no coinciden.")

            else:
                clave_correcta = nueva
                print("Clave cambiada.")
        elif int(opcion) == 3:
            print("Sos muy capaz, vos podes.")
        elif int(opcion) == 4:
            break





