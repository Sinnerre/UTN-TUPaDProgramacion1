print("Hola usuario!")
contraseña = input("Porfavor, ingrese una contraseña:")

if len(contraseña) >= 8 and len(contraseña) <= 14:
    print("Ha ingresado una contraseña correcta.")
else:
    print("Por favor, ingrese una contraseña de entre 8 y 14 carácteres.")