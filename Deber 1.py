# -------------------------------
# ESTRUCTURA: LISTA ENLAZADA
# Para manejar el inventario
# -------------------------------

class NodoProducto:
    def __init__(self, nombre, cantidad):
        self.nombre = nombre
        self.cantidad = cantidad
        self.siguiente = None


class Inventario:
    def __init__(self):
        self.cabeza = None

    def agregar_producto(self, nombre, cantidad):
        nuevo = NodoProducto(nombre, cantidad)
        nuevo.siguiente = self.cabeza
        self.cabeza = nuevo

    def mostrar_inventario(self):
        actual = self.cabeza
        print("\nInventario:")
        while actual:
            print(f"{actual.nombre} - Cantidad: {actual.cantidad}")
            actual = actual.siguiente

    def buscar_producto(self, nombre):
        actual = self.cabeza
        while actual:
            if actual.nombre == nombre:
                return actual
            actual = actual.siguiente
        return None


# -------------------------------
# ESTRUCTURA: COLA
# Para manejar pedidos FIFO
# -------------------------------

from collections import deque

class ColaPedidos:
    def __init__(self):
        self.cola = deque()

    def agregar_pedido(self, pedido):
        self.cola.append(pedido)

    def procesar_pedido(self):
        if self.cola:
            return self.cola.popleft()
        else:
            return None

    def mostrar_pedidos(self):
        print("\nPedidos pendientes:")
        for pedido in self.cola:
            print(pedido)


# -------------------------------
# ESTRUCTURA: PILA
# Para historial / deshacer
# -------------------------------

class PilaHistorial:
    def __init__(self):
        self.pila = []

    def registrar(self, accion):
        self.pila.append(accion)

    def deshacer(self):
        if self.pila:
            return self.pila.pop()
        return None


# -------------------------------
# PROGRAMA PRINCIPAL
# -------------------------------

def main():
    inventario = Inventario()
    pedidos = ColaPedidos()
    historial = PilaHistorial()

    # Agregar productos
    inventario.agregar_producto("Teclado", 10)
    inventario.agregar_producto("Mouse", 20)
    inventario.agregar_producto("Monitor", 5)
    historial.registrar("Se agregaron productos al inventario")

    inventario.mostrar_inventario()

    # Crear pedidos
    pedidos.agregar_pedido("Pedido 1 - Teclado")
    pedidos.agregar_pedido("Pedido 2 - Monitor")
    historial.registrar("Se agregaron pedidos")

    pedidos.mostrar_pedidos()

    # Procesar pedido
    pedido = pedidos.procesar_pedido()
    print("\nProcesando:", pedido)
    historial.registrar(f"Se procesó {pedido}")

    pedidos.mostrar_pedidos()

    # Deshacer última acción
    accion = historial.deshacer()
    print("\nAcción deshecha:", accion)


if __name__ == "__main__":
    main()