print("Hola usuario!")
nombre = input("Porfavor, ingrese su nombre:")

while not nombre.isalpha():
    nombre = input("Error. Ingrese un nombre válido:")
cantidad = input("Porfavor, ingrese la cantidad de productos a comprar:")
while not cantidad.isdigit() or int(cantidad) <= 0:
        cantidad = input("Error. Ingrese una cantidad válida:")

productos = ""
total_con_descuento = 0
total_sin_descuento = 0

for x in range(1, int(cantidad) + 1):
    precio = input(f"Producto {x}, Precio: ")
    while not precio.isdigit():
        precio = input("Error. Ingrese precio válido: ")
    descuento = input("Descuento (S/N): ")
    while descuento not in ["s", "S", "n", "N"]:
        descuento = input("Error. Ingrese S o N: ")
    total_sin_descuento += int(precio)
    if descuento == "s" or descuento == "S":
        precio_final = int(precio) * 0.9
    else:
        precio_final = int(precio)
    total_con_descuento += precio_final
    productos += f"Producto {x} - Precio: {precio} Descuento (S/N): {descuento}\n"

ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / int(cantidad)

print(f"Cliente: {nombre}")
print(f"Cantidad de productos: {cantidad}")
print(f"{productos}")

print(f"Total sin descuentos: {total_sin_descuento}$")
print(f"Total con descuentos: {total_con_descuento:.2f}$")
print(f"Ahorro: {ahorro:.2f}$")
print(f"Promedio por producto: {promedio:.2f}$")