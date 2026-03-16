print("valor de la compra")
valor_compra = float(input())
print("con que frecuencia viene a comprar digite numero de veces ")
frecuencia = int(input())
if valor_compra >= 100.000:
    print("tiene descuento")
    if frecuencia >= 4:
        descuento = valor_compra * 0.20 
        total = valor_compra - descuento
        print("su descuento es " , descuento)
        print("total a pagar es ",total)
    else:
        frecuencia < 4
        descuento = valor_compra * 0.10
        total = valor_compra - descuento
        print("su descuento es ",descuento)
        print("total a pagar es ",total)
else:

    print("no tiene descuento el total a pagar es ",valor_compra)