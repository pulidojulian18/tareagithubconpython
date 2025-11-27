class ArbolGeneral:
    def __init__(self):
        self.arbol = {}

    def agregar_nodo(self, nodo, hijos=None):
        if hijos is None:
            hijos = []
        self.arbol[nodo] = hijos

    def mostrar(self):
        for nodo, hijos in self.arbol.items():
            print(f"{nodo} -> {hijos}")

# Uso
arbol = ArbolGeneral()
arbol.agregar_nodo("A", ["B", "C"])
arbol.agregar_nodo("B", ["D", "E"])
arbol.agregar_nodo("C", [])
arbol.agregar_nodo("D", [])
arbol.agregar_nodo("E", [])

arbol.mostrar()
