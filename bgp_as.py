# Solicita el número de AS
as_numero = int(input("Ingrese el número de AS de BGP: "))

# Verifica si es un AS privado
if (64512 <= as_numero <= 65534) or (4200000000 <= as_numero <= 4294967294):
    print(f"El AS {as_numero} es PRIVADO.")
else:
    print(f"El AS {as_numero} es PÚBLICO.")