class Cliente:
    def __init__(self, id_cliente: str, nombre: str, correo: str):
        self.id_cliente = id_cliente
        self.nombre = nombre
        self.correo = correo

    def mostrar_informacion(self) -> None:
        print(f"[Cliente] {self.id_cliente} - {self.nombre} - {self.correo}")
