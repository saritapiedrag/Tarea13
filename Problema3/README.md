## Sistema de Protocolos con Pilas

## Descripción
Este programa simula el proceso de encapsulación y desencapsulación de datos en protocolos de red utilizando una pila.

## Enfoque
Se utiliza una pila para representar las capas del protocolo.
Durante el envío, las capas se apilan sobre los datos (encapsulación).
Durante la recepción, las capas se desapilan en orden inverso (desencapsulación).

## Funcionamiento
Encapsulación: push de capas + datos
Desencapsulación: pop en orden inverso

## Complejidad
Temporal: O(n)
Espacial: O(n)