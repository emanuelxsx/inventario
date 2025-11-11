# inventario.py

# Solicitar el nombre del producto
nombre = input("Ingrese el nombre del producto: ")

# Solicitar y validar el precio usando while
while True:
    try:
        precio = float(input("Ingrese el precio del producto: "))
        break  # Si la conversión es exitosa, salimos del ciclo
    ## Si ocurre un error 
    except ValueError:
         # mostramos un mensaje y repetimos la solicitud
        print("Dato inválido. El precio debe ser un número decimal. Intente nuevamente.")

# Solicitar y validar la cantidad usando while
while True:
    try:
        cantidad = int(input("Ingrese la cantidad del producto: "))
        break  # Si la conversión es exitosa, salimos del ciclo
    ## Si ocurre un error 
    except ValueError:
 # mostramos un mensaje y repetimos la solicitud
        print("Dato inválido. La cantidad debe ser un número entero. Intente nuevamente.")

# Calcular el costo total
costo_total = precio * cantidad

# Mostrar los resultados en consola
print(f"Producto: {nombre} / Precio: {precio} / Cantidad: {cantidad} / Total: {costo_total}")