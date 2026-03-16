print("ingrese su nota final")
nt = float (input())
if nt >= 3.0:
    print("aprobado")
    if nt > 4.5 :
        print("y con honores")
    else:
        print("aprobado")
else:
    print ("no aprobado")