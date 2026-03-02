hay_internet = input("¿El tiene luces encendidas?(si/no) ")

if hay_internet == "si":
    print("Paso 1: El equipo recibe energia")
    luz_roja = input("¿Tiene alguna luz roja? (si/no) ")

    if luz_roja == "si":
        print("Fallo detectado: Problema en la fibra óptica. Llame a soporte")
    else:
        print("Todo normal: Su conexión está operando al 100%")
else:
    print("Fallo crítico: Verifique que el equipo esté conectado a la corriente")