## Renderizado 3D con Pilas

## Descripción
Este programa simula el proceso de renderizado de superficies en un entorno 3D, resolviendo el problema de oclusión.

## Enfoque
Las superficies se ordenan por distancia al observador y se almacenan en una pila.
Las más lejanas se apilan primero, permitiendo que al desapilar se dibujen primero las cercanas.

## Funcionamiento
Ordenar superficies por distancia
Apilar superficies
Desapilar para renderizar en orden correcto

## Complejidad
Temporal: O(n log n)
Espacial: O(n)