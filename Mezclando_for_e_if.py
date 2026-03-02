print("---Filtro de seguridad--- ")
edades_acceso=[15,22,17,30,14]
for edad in edades_acceso:
    if edad>=18:
        print(f"Acceso concedido a la persona de {edad} años")
    else:
        print(f"Acceso denegado a la persona de {edad} años")
