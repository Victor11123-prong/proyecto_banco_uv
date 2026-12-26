"""Modulo B: lista doblemente enlazada de clientes."""


class Nodo:
    def __init__(self, cliente):
        self.cliente = cliente
        self.anterior = None
        self.siguiente = None


class ListaDoble:
    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.tamano = 0

    def insertar(self, cliente):
        """Inserta al final. Es O(1) porque se guarda la cola."""
        nuevo = Nodo(cliente)
        if self.cabeza is None:
            self.cabeza = nuevo
        else:
            nuevo.anterior = self.cola
            self.cola.siguiente = nuevo
        self.cola = nuevo
        self.tamano += 1

    def recorrer_adelante(self):
        """De la cabeza a la cola. Theta(n)."""
        clientes = []
        actual = self.cabeza
        while actual is not None:
            clientes.append(actual.cliente)
            actual = actual.siguiente
        return clientes

    def recorrer_atras(self):
        """De la cola a la cabeza. Theta(n)."""
        clientes = []
        actual = self.cola
        while actual is not None:
            clientes.append(actual.cliente)
            actual = actual.anterior
        return clientes

    def eliminar(self, nodo):
        """Quita un nodo que ya se encontro. Es O(1): solo cambia enlaces."""
        if nodo.anterior is None:
            self.cabeza = nodo.siguiente
        else:
            nodo.anterior.siguiente = nodo.siguiente

        if nodo.siguiente is None:
            self.cola = nodo.anterior
        else:
            nodo.siguiente.anterior = nodo.anterior

        self.tamano -= 1
