edad_usuario= int(input("introduce tu edad:"))
if edad_usuario >=18:
    print("Acceso concedido")
elif edad_usuario >=13:
    print("Acceso restringido:Eres adolescente,Ncesesitas permiso de un tutor")
else:
    print("Acceso Denegado,Eres menor de edad")
print("Gracias por usar el sistema")
