## Sistema de Interrupciones con Pilas

## Descripción
Este programa simula la gestión de interrupciones en un microcontrolador, permitiendo manejar interrupciones anidadas según su prioridad.

## Enfoque
Se utiliza una pila para almacenar las interrupciones en pausa.
Cuando llega una interrupción de mayor prioridad, la actual se guarda en la pila y se ejecuta la nueva.
Al finalizar, se recupera la interrupción anterior.

## Funcionamiento
Nueva interrupción → se compara prioridad
Mayor prioridad → push de la actual
Finalizar → pop para retomar

## Complejidad
Temporal: O(n)
Espacial: O(n)