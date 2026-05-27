print("Bienvenid@ a Otaku Sushi")
print("Menu: 1.- Pikachu Roll $4500")
print("      2.- Otaku Roll $5000")
print("      3.- Pulpo Venenoso Roll $5200")
print("      4.- Anguila Eléctrica Roll $4800")
PikaR=0
OtaR=0
TakoR=0
UnagiR=0
PikaRVal=4500
OtaRVal=5000
TakoRVal=5200
UnagiRVal=4800
Desc=0
while True:
    Sn="a"
    while Sn !="N":
        Sn=input("Desea agregar un roll a su pedido? (S/N): ").upper()
        if Sn == "N":
           print("Calculando total...")
        elif Sn != "S":
            print("No logro entender su seleccion, intente nuevamente")
        elif Sn == "S":
            while True:
                RollCont = int(input("Seleccione el roll a añadir (1/2/3/4): "))
                if RollCont != 1 and RollCont != 2 and RollCont != 3 and RollCont != 4 :
                    print("Lo siento, no entendi tu seleccion, seleccione de nuevo")
                elif RollCont==1:
                    PikaR=PikaR+1
                    print("1 Pikachu Roll añadido")
                    break
                elif RollCont==2:
                    OtaR=OtaR+1
                    print("1 Otaku Roll añadido")
                    break
                elif RollCont==3:
                    TakoR=TakoR+1
                    print("1 Pulpo Venenoso Roll añadido")
                    break
                elif RollCont==4:
                    UnagiR=UnagiR+1
                    print("1 Anguila Electrica Roll añadido")
                    break
    
    DescSN=input("Desea ingresar algun codigo de descuento?(S/N) Presione X para volver al menu: ").upper()
    if DescSN == "S":
        while True:    
            cod=input("Ingresar codigo: ").lower()
            if cod == "soyotaku":
                Desc=0.1
                break
            elif cod != "soyotaku":
                print("Codigo no valido, desea ingresarlo de nuevo?")
                codSN=input("S/N/X: ").upper()
                if codSN=="S":
                    print("Volviendo")
                elif codSN!="S":
                    break
        break          
    elif DescSN == "N":
        print("Calculando total...")   
        break 
    elif DescSN=="X":
        print("Volviendo")
    elif DescSN != "S" and "N" and "X":
        print("Error, calculando total...")
        break
Total=(PikaR*PikaRVal)+(OtaR*OtaRVal)+(TakoR*TakoRVal)+(UnagiR*UnagiRVal)            

Totprod=PikaR+OtaR+TakoR+UnagiR
print("TOTAL PRODUCTOS: ", Totprod)
print("Pikachu roll: ", PikaR)   
print("Otaku roll: ",OtaR)
print("Pulpo Venenoso roll:",TakoR) 
print("Anguila Electrica roll: ",UnagiR)
print("Subtotal a pagar:", Total)
print("Descuento: ",Total*Desc)
Total=Total-(Total*Desc)
print("Total a pagar: ", Total)
