
# 1. MATRIZ DE INVENTARIO (Mínimo 5 artículos)
# Formato: [Código, Nombre, Stock Actual, Stock Mínimo]
inventario = [
    ["A001", "Teclado Mecánico", 12, 15],
    ["A002", "Mouse Inalámbrico", 25, 20],
    ["A003", "Monitor 24''", 4, 8],
    ["A004", "Auriculares Gamer", 15, 15],
    ["A005", "Alfombrilla XL", 3, 10]
]

# 2. MÓDULO / FUNCIÓN (Lógica de Negocio)
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir según las reglas del negocio.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# 3. PROCESAMIENTO Y SALIDA DE DATOS
def generar_reporte_pedidos(matriz_productos):
    print("=============================================")
    print("       REPORTE DE PEDIDOS DE REABASTECIMIENTO  ")
    print("=============================================")
    print(f"{'ARTÍCULO':<25} | {'CANTIDAD A PEDIR':<15}")
    print("-" * 45)
    
    # Recorremos la matriz fila por fila
    for producto in matriz_productos:
        nombre = producto[1]
        stock_actual = producto[2]
        stock_minimo = producto[3]
        
        # Llamada al módulo para aplicar la lógica
        cantidad_final = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        
        # Mostramos en la lista de pedidos
        print(f"{nombre:<25} | {cantidad_final:<15}")
    
    print("=============================================")

# Ejecución del programa
if __name__ == "__main__":
    generar_reporte_pedidos(inventario)