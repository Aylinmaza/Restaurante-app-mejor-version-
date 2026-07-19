from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self):
        self.productos: list[Producto] = []
        self.clientes: list[Cliente] = []

    def registrar_producto(self, producto: Producto) -> None:
        if any(p.codigo == producto.codigo for p in self.productos):
            raise ValueError("El código del producto ya existe.")
        self.productos.append(producto)

    def listar_productos(self) -> None:
        for p in self.productos:
            p.mostrar_informacion()

    def registrar_cliente(self, cliente: Cliente) -> None:
        if any(c.id_cliente == cliente.id_cliente for c in self.clientes):
            raise ValueError("La identificación del cliente ya existe.")
        self.clientes.append(cliente)

    def listar_clientes(self) -> None:
        for c in self.clientes:
            c.mostrar_informacion()
