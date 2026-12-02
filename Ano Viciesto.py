anio = int(input("Ingresa el año: "))
if anio % 4 == 0:
    if anio % 100 == 0:
        if anio % 400 == 0:
            print("Año biciesto")
        else:
            print("No Biciesto")
    else:
        print("Año Biciesto")
else:
    print("No Biciesto")
