# Función que valida si la sintaxis está balanceada
def validar_sintaxis(expresion):
    
    # Creamos una pila usando una lista
    # Aquí guardaremos los símbolos de apertura
    pila = []

    # Diccionario para relacionar cierres con aperturas
    # Sirve para validar pares correctos
    pares = {
        ')': '(',
        '}': '{',
        ']': '['
    }

    # Recorremos cada carácter de la expresión
    for caracter in expresion:

        # Si es un símbolo de apertura, lo guardamos
        if caracter in "({[":
            pila.append(caracter)

        # Si es un símbolo de cierre
        elif caracter in ")}]":
            
            # Si la pila está vacía → error
            # Significa que hay cierre sin apertura
            if len(pila) == 0:
                return False
            
            # Sacamos el último elemento (LIFO)
            ultimo = pila.pop()

            # Verificamos si coincide con el tipo correcto
            if pares[caracter] != ultimo:
                return False

    # Al final, la pila debe estar vacía
    # Si no lo está → hay aperturas sin cerrar
    return len(pila) == 0


# Programa principal
while True:
    print("\n--- Validador de Sintaxis ---")
    print("Ingrese una expresión o escriba 'salir'")

    expresion = input("Expresión: ")

    if expresion.lower() == "salir":
        break

    # Llamamos a la función
    if validar_sintaxis(expresion):
        print("✅ Sintaxis correcta")
    else:
        print("❌ Sintaxis incorrecta")