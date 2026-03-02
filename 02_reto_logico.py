Edad = int(input("Ingrese su edad: "))
if Edad>=12:
    Altura = int(input("Ingrese su altura en cm: "))
    if Altura>=130:
        print("Puede subir a la montaña rusa")
    else:
        print("No puede subir a la montaña rusa")
else:
    print("No puede subir a la montaña rusa")
