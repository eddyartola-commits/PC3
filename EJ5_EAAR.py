# EAAR
# Condicionales
# Solicitamos datos



print("Elige una bebida")
lista = "1.Cafe" "\n" "2.Te" "\n" "3.Chocolate Caliente"
print(lista)
print("")
opc = int(input())

if opc == 1:
    print("Cafe")
elif opc == 2:
    print("Te")
elif opc == 3:
    print("Chocolate caliente")
else:
    print("Opcion invalida")