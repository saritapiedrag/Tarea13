# Clase Pila para guardar estados de interrupciones
class PilaInterrupciones:
    def __init__(self):
        # Lista que almacena los estados
        self.items = []

    def push(self, item):
        # Guarda un nuevo estado en la pila
        self.items.append(item)

    def pop(self):
        # Retorna el último estado guardado (LIFO)
        if not self.esta_vacia():
            return self.items.pop()
        return None

    def esta_vacia(self):
        # Verifica si la pila está vacía
        return len(self.items) == 0


# Clase que representa una interrupción
class Interrupcion:
    def __init__(self, nombre, prioridad):
        # Nombre de la interrupción (ej: Sensor, Timer, etc.)
        self.nombre = nombre
        
        # Prioridad (mayor número = más importante)
        self.prioridad = prioridad


# Función que maneja las interrupciones
def manejar_interrupciones():
    
    pila = PilaInterrupciones()  # Pila para guardar estados
    actual = None  # Interrupción actual en ejecución

    while True:
        print("\n--- Sistema de Interrupciones ---")
        print("1. Nueva interrupción")
        print("2. Finalizar interrupción actual")
        print("3. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre de la interrupción: ")
            prioridad = int(input("Prioridad (número mayor = más importante): "))

            nueva = Interrupcion(nombre, prioridad)

            # Si no hay interrupción en ejecución
            if actual is None:
                actual = nueva
                print(f"Ejecutando interrupción: {actual.nombre}")

            else:
                # Si la nueva tiene mayor prioridad
                if nueva.prioridad > actual.prioridad:
                    
                    # Guardamos la actual en la pila
                    print(f"Pausando {actual.nombre} y guardando en pila")
                    pila.push(actual)

                    # Ejecutamos la nueva
                    actual = nueva
                    print(f"Ejecutando interrupción: {actual.nombre}")

                else:
                    print("Interrupción ignorada (menor prioridad)")

        elif opcion == "2":
            # Finalizamos la interrupción actual
            if actual is not None:
                print(f"Finalizando: {actual.nombre}")

                # Si hay algo en la pila → retomamos
                if not pila.esta_vacia():
                    actual = pila.pop()
                    print(f"Retomando: {actual.nombre}")
                else:
                    actual = None
                    print("No hay más interrupciones")

            else:
                print("No hay interrupciones en ejecución")

        elif opcion == "3":
            break

        else:
            print("Opción inválida")


# Ejecutamos el sistema
manejar_interrupciones()