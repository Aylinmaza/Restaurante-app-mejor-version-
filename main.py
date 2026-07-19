from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def menu():
    restaurante = Restaurante()
    while True:
        print("""
========================================
        SISTEMA DE RESTAURANTE
========================================
1. Registrar producto
2. Registrar bebida
3. Registrar cliente
----------------------------------------
4. Listar productos
5. Listar clientes
----------------------------------------
6. Salir
""")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            codigo = input("Código: ")
            nombre = input("Nombre: ")
            categoria = input("Categoría: ")
            precio = float(input("Precio: "))
            restaurante.registrar_producto(Producto(codigo, nombre, categoria, precio))

        elif opcion == "2":
            codigo = input("Código: ")
            nombre = input("Nombre: ")
            categoria = input("Categoría: ")
            precio = float(input("Precio: "))
            tamano = input("Tamaño: ")
            restaurante.registrar_producto(Bebida(codigo, nombre, categoria, precio, tamano))

        elif opcion == "3":
            id_cliente = input("ID Cliente: ")
            nombre = input("Nombre: ")
            correo = input("Correo: ")
            restaurante.registrar_cliente(Cliente(id_cliente, nombre, correo))

        elif opcion == "4":
            restaurante.listar_productos()

        elif opcion == "5":
            restaurante.listar_clientes()

        elif opcion == "6":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    menu()
