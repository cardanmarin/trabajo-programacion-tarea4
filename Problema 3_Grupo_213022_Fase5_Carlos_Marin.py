#Nombr del estudiante: Carlos Daniel Marin Amaris
#Grupo: 213022
#Programa. Ingenieria de Sistemas
#Codigo fuente: Autoria propia
#      =====

inventario = [[101, "Memoria Ram", 12, 50],
              [102, "Disco Duro", 16, 50],
              [103, "Teclados", 50, 50],
              [104, "Mouse", 60, 50],
              [105, "Monitores", 20, 50]] 
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0
print("Lista de Pedido para reposicion de inventario")
for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    pedido = calcular_pedido(stock_actual, stock_minimo)
    print(nombre, "-cantidad a pedir:", pedido)
