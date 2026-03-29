## Sistema de Navegación con Pilas

## Descripción
Este programa simula un robot que navega en un almacén y guarda sus movimientos utilizando una pila. Cuando encuentra un obstáculo, puede deshacer sus movimientos en orden inverso.

## Enfoque
Se utiliza una pila (estructura LIFO) para almacenar los movimientos del robot.
Cuando ocurre un obstáculo, se aplican operaciones pop para recuperar los movimientos en orden inverso y deshacer la ruta.

## Operaciones usadas
- push: guardar movimiento
- pop: eliminar y recuperar movimiento
- peek: consultar último movimiento

## Complejidad
- Temporal: O(n) al deshacer movimientos
- Espacial: O(n) por almacenamiento de movimientos