
# PROBLEMA 3: CONTROL DE INVENTARIO Y ABASTECIMIENTO

# Matriz con los datos de los artículos
inventario = [
    ["A001", "Arroz", 10, 25],
    ["A002", "Aceite", 30, 20],
    ["A003", "Azúcar", 8, 15],
    ["A004", "Leche", 12, 30],
    ["A005", "Harina", 18, 18]
]

# Funcion para calcular la cantidad que se debe pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad

# Recorrer la matriz y mostrar los resultados
print("CONTROL DE INVENTARIO")
print("----------------------------------------")
print("ARTICULO       STOCK ACTUAL    CANTIDAD A PEDIR")
print("----------------------------------------")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print(nombre, "       ", stock_actual, "             ", cantidad_pedir)

print("----------------------------------------")
print("Proceso de inventario finalizado.")
