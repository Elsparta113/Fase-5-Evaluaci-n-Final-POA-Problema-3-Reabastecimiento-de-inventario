# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 3: Reabastecimiento de inventario

Estudiante: Johan David Leon Melo
Grupo: 213022B_2204

Descripción:
    El programa recorre una matriz de inventario con el formato
    [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    y, mediante una función, determina la cantidad exacta que se debe pedir
    de cada artículo:
        - Si el stock actual es menor que el stock mínimo:
              cantidad a pedir = stock mínimo - stock actual
        - Si el stock actual es mayor o igual al stock mínimo:
              cantidad a pedir = 0
    Al final muestra la lista con el nombre de cada artículo y la cantidad a pedir.
"""

# ------------------------------------------------------------
# Datos iniciales: matriz de inventario (al menos 5 artículos)
# Cada fila: [código, nombre, stock actual, stock mínimo requerido]
# ------------------------------------------------------------
inventario = [
    ["A001", "Aceite motor 20W50 (galón)", 12, 20],
    ["A002", "Filtro de aceite", 25, 15],
    ["A003", "Refrigerante (litro)", 8, 10],
    ["A004", "Líquido de frenos (botella)", 6, 6],
    ["A005", "Aditivo para combustible", 3, 12],
    ["A006", "Limpiaparabrisas (par)", 9, 5],
]

# Posiciones de cada columna dentro de una fila de la matriz
COL_CODIGO = 0
COL_NOMBRE = 1
COL_STOCK_ACTUAL = 2
COL_STOCK_MINIMO = 3


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve la cantidad exacta a pedir de un artículo.

    Si el stock actual es menor que el mínimo requerido, se pide la diferencia;
    en caso contrario no hace falta pedir nada (cero).
    """
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


def mostrar_informe(matriz):
    """Recorre la matriz, calcula la cantidad a pedir de cada artículo
    y muestra el informe de reabastecimiento."""
    print("=" * 72)
    print("        INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 72)
    print(f"{'Código':<8}{'Artículo':<32}{'Actual':>8}{'Mínimo':>8}{'A pedir':>10}")
    print("-" * 72)

    articulos_por_pedir = 0
    total_unidades = 0

    # Estructura repetitiva: se recorre cada fila (artículo) de la matriz
    for fila in matriz:
        codigo = fila[COL_CODIGO]
        nombre = fila[COL_NOMBRE]
        stock_actual = fila[COL_STOCK_ACTUAL]
        stock_minimo = fila[COL_STOCK_MINIMO]

        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

        if cantidad > 0:
            articulos_por_pedir = articulos_por_pedir + 1
            total_unidades = total_unidades + cantidad

        print(f"{codigo:<8}{nombre:<32}{stock_actual:>8}{stock_minimo:>8}{cantidad:>10}")

    print("-" * 72)
    print(f"Artículos que necesitan reabastecimiento: {articulos_por_pedir} de {len(matriz)}")
    print(f"Total de unidades a solicitar: {total_unidades}")
    print("=" * 72)


# ------------------------------------------------------------
# Programa principal
# ------------------------------------------------------------
if __name__ == "__main__":
    mostrar_informe(inventario)
