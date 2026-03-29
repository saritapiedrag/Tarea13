# Clase Pila para manejar las capas
class PilaCapas:
    def __init__(self):
        # Lista para almacenar las capas
        self.items = []

    def push(self, item):
        # Agrega una capa encima (encapsular)
        self.items.append(item)

    def pop(self):
        # Verifica que haya elementos antes de sacar
        if not self.esta_vacia():
            return self.items.pop()
        return None

    def esta_vacia(self):
        # Retorna True si la pila está vacía
        return len(self.items) == 0


# Función para encapsular datos
def encapsular_datos(datos, pila):
    print("\n Encapsulando datos...\n")

    # Definimos las capas del modelo (simplificado)
    capas = ["Aplicación", "Transporte", "Red", "Enlace"]

    # Recorremos las capas y las apilamos
    for capa in capas:
        print(f"Agregando capa: {capa}")
        pila.push(capa)

    # Finalmente agregamos los datos
    pila.push(datos)
    print("Datos encapsulados correctamente\n")


# Función para desencapsular datos
def desencapsular_datos(pila):
    print("\n Desencapsulando datos...\n")

    # while porque no sabemos cuántos elementos hay
    while not pila.esta_vacia():
        elemento = pila.pop()

        # Verificamos si es el dato original o una capa
        if elemento in ["Aplicación", "Transporte", "Red", "Enlace"]:
            print(f"Quitando capa: {elemento}")
        else:
            print(f"Datos recibidos: {elemento}")


# Programa principal
pila = PilaCapas()

while True:
    print("\n--- Sistema de Protocolos ---")
    print("1. Enviar datos (Encapsular)")
    print("2. Recibir datos (Desencapsular)")
    print("3. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        datos = input("Ingrese los datos a enviar: ")
        encapsular_datos(datos, pila)

    elif opcion == "2":
        desencapsular_datos(pila)

    elif opcion == "3":
        break

    else:
        print("Opción inválida")