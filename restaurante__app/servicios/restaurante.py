class Restaurante:
    
    def __init__(self):
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto) -> None:
        self.productos.append(producto)

    def agregar_usuario(self, usuario) -> None:
        self.clientes.append(usuario)

    def mostrar_productos(self) -> None:
        for producto in self.productos:
            print(producto)

    def mostrar_usuarios(self) -> None:
        for cliente in self.clientes:
            print(cliente)