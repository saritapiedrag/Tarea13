# Definimos una clase llamada Pila
# Usamos una clase porque queremos encapsular el comportamiento de una pila (estructura LIFO)
class PilaConstruccion:
    
    # Constructor de la clase
    def __init__(self):
        # Creamos una lista vacía donde se almacenarán los elementos
        # Se usa lista porque Python ya permite operaciones tipo pila (append y pop)
        self.items = []

    # Usamos método push que sirve para agregar elementos a la pila
    def push(self, item):
        # append agrega al final de la lista → representa la "cima" de la pila
        self.items.append(item)

    # Usamos método pop que elimina y devuelve el último elemento agregado
    def pop(self):
        # Verificamos si la pila NO está vacía
        # Esto evita errores al intentar sacar un elemento inexistente
        if not self.esta_vacia():
            # pop() elimina el último elemento → comportamiento LIFO
            return self.items.pop()
        
        # Si está vacía, no hay nada que devolver
        return None

    # Usamos método peek que permite ver el último elemento sin eliminarlo
    def peek(self):
        # Verificamos que haya elementos
        if not self.esta_vacia():
            # -1 accede al último elemento de la lista
            return self.items[-1]
        
        return None

    # Método para verificar si la pila está vacía
    def esta_vacia(self):
        # Si la longitud es 0, la pila está vacía
        return len(self.items) == 0


# Función para deshacer los movimientos del robot
def deshacer_movimientos(pila):
    # Mensaje informativo
    print("\n🚧 Obstáculo encontrado. Deshaciendo ruta...\n")

    # while se usa porque no sabemos cuántos movimientos hay
    # Se ejecuta hasta que la pila quede vacía
    while not pila.esta_vacia():
        
        # Sacamos el último movimiento realizado
        movimiento = pila.pop()

        # Usamos if/elif para identificar el tipo de movimiento
        # y aplicar su acción contraria

        if movimiento == "Avanzar":
            # Si avanzó, para deshacer debe retroceder
            print("Retroceder")

        elif movimiento == "Girar Derecha":
            # Si giró a la derecha, se deshace girando a la izquierda
            print("Girar Izquierda")

        elif movimiento == "Girar Izquierda":
            # Si giró a la izquierda, se deshace girando a la derecha
            print("Girar Derecha")


# Programa principal

# Creamos una instancia de la pila
# Esto representa la memoria de movimientos del robot
pila = PilaConstruccion()

# Bucle infinito para mantener el programa en ejecución
# Se usa while True porque el usuario decide cuándo salir
while True:
    
    # Mostramos el menú de opciones al usuario
    print("\n1. Avanzar")
    print("2. Girar Derecha")
    print("3. Girar Izquierda")
    print("4. Obstáculo (Deshacer)")
    print("5. Salir")

    # Pedimos al usuario que ingrese una opción
    opcion = input("Seleccione una opción: ")

    # Evaluamos la opción ingresada

    if opcion == "1":
        # Guardamos el movimiento en la pila
        pila.push("Avanzar")
        print("Movimiento guardado")

    elif opcion == "2":
        pila.push("Girar Derecha")
        print("Movimiento guardado")

    elif opcion == "3":
        pila.push("Girar Izquierda")
        print("Movimiento guardado")

    elif opcion == "4":
        # Llamamos a la función que deshace los movimientos
        # Aquí es donde realmente usamos la pila
        deshacer_movimientos(pila)

    elif opcion == "5":
        # break termina el ciclo while → salir del programa
        break

    else:
        # Si el usuario ingresa algo inválido
        print("Opción inválida")