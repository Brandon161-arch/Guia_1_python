total_ahorrado=0
for mes in range(1,4):
    consignacion=int(input(f"¿Cuanto dinero vas ahorrar en el mes {mes}?"))
    total_ahorrado=total_ahorrado+consignacion
    print(f"Llevas acumulado {total_ahorrado} pesos")
print(f"El total ahorrado es {total_ahorrado} pesos")
