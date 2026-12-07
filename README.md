# Fase 5 – Evaluación Final POA · Problema 3: Reabastecimiento de inventario

**Curso:** Fundamentos de Programación (213022) – UNAD
**Estudiante:** Johan David Leon Melo · **Grupo:** 213022B_2204

## Descripción
Programa en Python que recorre una matriz de inventario con el formato
`[Código, Nombre, Stock actual, Stock mínimo requerido]` y, mediante la función
`calcular_cantidad_a_pedir()`, determina cuántas unidades hay que pedir de cada artículo:

- Si el stock actual es menor que el mínimo → se pide `stock mínimo - stock actual`.
- Si el stock actual es mayor o igual al mínimo → se pide `0`.

Al final muestra un informe con el nombre de cada artículo y la cantidad a solicitar.

## Ejecución
```bash
python inventario_reabastecimiento.py
```

## Salida esperada (resumen)
| Artículo | Actual | Mínimo | A pedir |
|---|---|---|---|
| Aceite motor 20W50 (galón) | 12 | 20 | 8 |
| Filtro de aceite | 25 | 15 | 0 |
| Refrigerante (litro) | 8 | 10 | 2 |
| Líquido de frenos (botella) | 6 | 6 | 0 |
| Aditivo para combustible | 3 | 12 | 9 |
| Limpiaparabrisas (par) | 9 | 5 | 0 |

3 de 6 artículos necesitan reabastecimiento; total de unidades a solicitar: 19.
