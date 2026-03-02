caja_registradora=0
for compra in range(1,6):
    precio=int(input("Ingrese el precio del producto:"))
    caja_registradora+=precio
print(f"Total acumulado: ${caja_registradora}")
