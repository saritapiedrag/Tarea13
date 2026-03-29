# Creamos la clase Pila para manejar superficies
class PilaSuperficie:
    def __init__(self):
        # Lista donde se guardan las superficies
        self.items = []

    def push(self, item):
        # Agrega una superficie a la pila
        self.items.append(item)

    def pop(self):
        # Verifica que no esté vacía antes de sacar
        if not self.esta_vacia():
            return self.items.pop()
        return None

    def esta_vacia(self):
        # Retorna True si no hay elementos
        return len(self.items) == 0


# Función para renderizar superficies
def renderizar_superficies(superficies):
    print("\n🎨 Iniciando renderizado...\n")

    pila = PilaSuperficie()

    # Ordenamos las superficies por distancia (mayor = más lejos)
    # reverse=True → de lejos a cerca
    superficies_ordenadas = sorted(superficies, key=lambda x: x[1], reverse=True)

    # Apilamos las superficies
    for superficie in superficies_ordenadas:
        print(f"Apilando superficie: {superficie[0]} (distancia {superficie[1]})")
        pila.push(superficie)

    print("\n🖼️ Dibujando superficies...\n")

    # Desapilamos → primero salen las cercanas
    while not pila.esta_vacia():
        superficie = pila.pop()
        print(f"Dibujando: {superficie[0]} (distancia {superficie[1]})")


# Programa principal
while True:
    print("\n--- Renderizado 3D ---")
    print("1. Ingresar superficies")
    print("2. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        superficies = []

        cantidad = int(input("¿Cuántas superficies desea ingresar?: "))

        # Se usa for porque sabemos cuántas superficies ingresar
        for i in range(cantidad):
            nombre = input(f"Nombre de la superficie {i+1}: ")
            distancia = float(input(f"Distancia al espectador: "))
            
            # Guardamos como tupla (nombre, distancia)
            superficies.append((nombre, distancia))

        renderizar_superficies(superficies)

    elif opcion == "2":
        break

    else:
        print("Opción inválida")