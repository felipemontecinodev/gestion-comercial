
productos = [
    {'codigo': '001', 'nombre': 'Teclado', 'precio': '15000', 'stock': '20'},
    {'codigo': '002', 'nombre': 'Mouse', 'precio': '8000', 'stock': '30'},
    {'codigo': '003', 'nombre': 'Monitor 24 pulgadas', 'precio': '120000', 'stock': '10'},
    {'codigo': '004', 'nombre': 'Audifonos con microfono', 'precio': '25000', 'stock': '15'},
    {'codigo': '005', 'nombre': 'Webcam HD', 'precio': '32000', 'stock': '12'},
    {'codigo': '006', 'nombre': 'Mousepad XL', 'precio': '9500', 'stock': '40'},
    {'codigo': '007', 'nombre': 'Disco SSD 500GB', 'precio': '45000', 'stock': '18'},
    {'codigo': '008', 'nombre': 'Memoria RAM 8GB', 'precio': '28000', 'stock': '25'},
    {'codigo': '009', 'nombre': 'Parlantes USB', 'precio': '14000', 'stock': '22'},
    {'codigo': '010', 'nombre': 'Cable HDMI 2m', 'precio': '5000', 'stock': '50'}
]

while (True):
    print('''
    ----- SISTEMA DE INVENTARIO -----
    1. Registrar producto
    2. Listar productos
    3. Buscar producto
    4. Actualizar producto
    5. Eliminar producto
    6. Consultar resumen de inventario
    7. Salir''')
    opcion = input("Ingrese una opción: ")

    match opcion:
        case '1':
            
            estado_registro = True

            codigo = input("Ingrese código del producto: ")

            if not codigo:
                print('El codigo es obligatorio')
                estado_registro = False
            
            encontrado = [p for p in productos if p["codigo"].lower() == codigo.lower()]
            if encontrado:
                print(f"El código {codigo} ya existe, ingrese otro")
                continue

            nombre = input("Ingrese nombre del producto: ")

            if not nombre:
                print('El nombre del producto es obligatorio')
                estado_registro = False
            
            precio = input("Ingrese precio del producto: ")

            if int(precio) <= 0:
                print('El precio debe ser mayor que 0')
                estado_registro = False
 
            stock = input("Ingrese stock del producto: ")

            if int(stock) <= 0:
                print('El stock debe ser mayor que 0')
                estado_registro = False

            if not estado_registro:
                print('No se puede registrar el producto')
            else:
                producto = {"codigo": codigo, "nombre": nombre, "precio": precio, "stock": stock}
                productos.append(producto)
                print("Producto agregado ✅.")
        case '2':
            print("----- LISTA DE PRODUCTOS -----")
            for i in range(productos):
                print(productos[i])
        case '3':
            buscado = input('Ingrese el codigo del producto que busca: ')
            estado = False
            for i in range(len(productos)):
                if productos[i]['codigo'].lower() == buscado.lower():
                    print('Producto encontrado:')
                    print(productos[i])
                    estado = True
            if not estado:
                print("El código no existe.")
            
        case '4':
            buscado = input('Ingrese el codigo del producto a editar: ')
            estado = False
            for i in range(len(productos)):
                if productos[i]['codigo'] == buscado.lower():
                    encontrado = productos[i]
                    estado = True
                    while(True):
                        print(encontrado)
                        print('¿Qué desea editar?')
                        print('1. Nombre')
                        print('2. Precio')
                        print('3. Stock')
                        print('4. Volver')
                        opcion = input("Seleccione una opción: ")
                                
                        match opcion:
                            case '1':
                                nuevo_nombre = input('Ingrese el nuevo nombre: ')
                                encontrado['nombre'] = nuevo_nombre
                                print('Nombre actualizado con éxito ✅')
                            case '2':
                                nuevo_precio = input('Ingrese el nuevo precio: ')
                                encontrado['precio'] = nuevo_precio
                                print('Precio actualizado con éxito ✅')
                            case '3':
                                nuevo_stock = input("Ingrese el nuevo stock: ")
                                encontrado['stock'] = nuevo_stock
                                print('Stock actualizado con éxito ✅')
                            case '4':
                                break
                            case _:
                                print('Opción inválida')
            if not estado:
                print('El código no existe')

        case '5':
            print('¿Qué producto desea eliminar?')
            print("----- LISTA DE PRODUCTOS -----")
            for producto in productos:
                print('----------------------------------')
                print(f'Codigo: {producto["codigo"]}')
                print(f'Nombre: {producto["nombre"]}')
                print(f'Precio: {producto["precio"]}')
                print(f'Stock: {producto["stock"]}')

            codigo = input("Ingrese el código del producto a eliminar: ")

            for producto in productos:
                if producto['codigo'] == codigo:
                    productos.remove(producto)
                    print('Producto eliminado con éxito ✅')
        case '6':
            productos_registrados = len(productos)
            stock_total = sum(int(producto['stock']) for producto in productos)
            valor_total = sum(int(producto['precio']) * int(producto['stock']) for producto in productos)

            print(f'''
            ----- RESUMEN DE INVENTARIO -----
            Productos registrados: {productos_registrados}
            Unidades disponibles: {stock_total}
            Valor total del inventario: ${valor_total}
            ''')
            print('Productos con stock crítico:')
            for i in range(len(productos)):
                if int(productos[i]['stock']) <= 5:
                    print(f'- {productos[i]['nombre']}: {productos[i]['stock']} unidades')
        case '7':
            print('Saliendo...')
            break
        case _:
            print('Opción inválida')