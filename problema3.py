# Fase 5 - Fundamentos de Programación
# Problema 3: inventario y reabastecimiento
# Datos de ejemplo

def calcular_cantidad(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def mostrar_informe(inventario):
    print('INFORME DE REABASTECIMIENTO')
    print(f"{'Artículo':<20} {'Cantidad a pedir':>18}")
    print('-' * 39)
    for articulo in inventario:
        nombre = articulo[1]
        cantidad = calcular_cantidad(articulo[2], articulo[3])
        print(f'{nombre:<20} {cantidad:>18}')


def principal():
    inventario = [
        ['A001', 'Cuadernos', 8, 15],
        ['A002', 'Lápices', 25, 20],
        ['A003', 'Borradores', 10, 10],
        ['A004', 'Marcadores', 0, 12],
        ['A005', 'Reglas', 6, 10]
    ]
    mostrar_informe(inventario)


if __name__ == '__main__':
    principal()
