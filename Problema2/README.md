## Validador de Sintaxis con Pilas

## Descripción
Este programa valida si una expresión tiene correctamente balanceados los símbolos (), {} y [].

## Enfoque
Se utiliza una pila para almacenar los símbolos de apertura.
Cuando se encuentra un símbolo de cierre, se compara con el último elemento de la pila para verificar que coincidan.

## Funcionamiento
Símbolos de apertura → se apilan
Símbolos de cierre → se desapilan y validan
Si hay error en el orden o faltan elementos → sintaxis incorrecta

## Operaciones usadas
- Temporal: O(n)
- Espacial: O(n)