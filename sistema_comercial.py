num_ventas = 0
unidades_venta = 0
total_recaudado = 0
venta_mayor = 0

while (True):
    print('''
    1. Registrar venta
    2. Consultar resumen
    3. Finalizar jornada
    ''')
    opcion = input("Ingrese una opción").strip()

    match opcion:
        case '1': 
            nom_prod = input("Ingrese nombre del producto: ").strip()
            precio_uni = int(input("Ingrese precio unitario del producto: "))
            cantidad_uni = int(input("¿Cuantas unidades quiere comprar?"))

            estado_compra = True

            if not nom_prod:
                print("El nombre del producto es obligatorio")
                estado_compra = False

            if precio_uni <= 0:
                print("El precio unitario debe ser mayor que cero")
                estado_compra = False

            if cantidad_uni <= 0:
                print("La cantidad debe ser mayor que cero")
                estado_compra = False
                
            if not estado_compra:
                print("¡No se puede procesar la compra!")

            else:
                sub_total = precio_uni * cantidad_uni
                unidades_venta += cantidad_uni

                if sub_total >= 50000:
                    descuento = 10
                elif sub_total >= 20000:
                    descuento = 5
                else:
                    descuento = 0

                total = sub_total * (1 - (descuento/100))
                total_recaudado += total
                venta_mayor = max(venta_mayor, total)
                monto_desc = sub_total - total
                num_ventas += 1
                
                print(f'''
                ----- RESUMEN DE COMPRA -----
                Producto: {nom_prod}
                Cantidad: {cantidad_uni}
                Precio unitario: {precio_uni}
                Subtotal: ${sub_total}
                Descuento aplicado: {descuento}%
                Monto descontado: ${monto_desc:.0f}
                Total a pagar: ${total:.0f}
                ''')

                resumen = (f'''
                ----- RESUMEN DE VENTAS -----
                Ventas realizadas: {num_ventas}
                Unidades vendidas: {unidades_venta}
                Total recaudado: ${total_recaudado:.0f}
                Promedio por venta: ${total_recaudado/num_ventas:.0f}
                Venta de mayor importe: ${venta_mayor:.0f}
                ''')
        case '2':
            if num_ventas == 0:
               print("No hay ventas registradas.")
            else:
                print(resumen)
        case '3':
            if num_ventas == 0:
                print("No hay ventas registradas para esta jornada.")
            else:
                print(resumen)
            print("Saliendo...")
            break
        case _:
            print("Opción no válida")
            
