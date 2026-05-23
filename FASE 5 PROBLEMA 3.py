#Nombre del Estudiante: Diego Fernando Riascos Pino
#Grupo: 	213022_479
#Programa: Ingeniería Electrónica
#Código Fuente: Autoría propia


# Función para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):

    # Verificar si el stock actual es menor al mínimo
    if stock_actual < stock_minimo:

        # Calcular diferencia
        cantidad = stock_minimo - stock_actual

    else:

        # Si hay suficiente stock
        cantidad = 0

    return cantidad


# Matriz del inventario
inventario = [
    ["A001", "Tornillos", 25, 50],
    ["A002", "Tuercas", 40, 30],
    ["A003", "Arandelas", 10, 25],
    ["A004", "Clavos", 100, 100],
    ["A005", "Pegante", 5, 20]
]


# Título
print("LISTA DE PEDIDOS")
print("----------------")


# Recorrer la matriz
for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # Llamar función
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    # Mostrar resultados
    print("Código:", codigo)
    print("Artículo:", nombre)
    print("Cantidad a pedir:", cantidad_pedir)
    print("----------------")