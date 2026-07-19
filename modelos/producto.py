class Producto:
    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float):
        if not nombre or not categoria:
            raise ValueError("Nombre y categoría no pueden estar vacíos.")
        if precio <= 0:
            raise ValueError("El precio debe ser mayor que cero.")
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def mostrar_informacion(self) -> None:
        print(f"[Producto] {self.codigo} - {self.nombre} ({self.categoria}) - ${self.precio:.2f}")
