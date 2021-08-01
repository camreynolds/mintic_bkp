productos = int(input("Ingrese el número de productos: "))
valor_unitario = 200

costo = valor_unitario * productos
docenas = int(productos / 12)

if docenas > 3:
    descuento = costo * 0.15
else:
    descuento = costo * 0.1

pago = costo - descuento

if descuento < 3:
    obsequio = 0
else:
    obsequio = docenas - 3

print("Costo: ", costo)
print("Pago: ", pago)
print("Obsequio: ", obsequio)