# 🍽️ Restaurante App

## Aylin Maribel Maza Guamán 

## 📌 Descripción
Este proyecto implementa un sistema básico de administración para un restaurante, desarrollado en **Python** con una estructura modular.  
Permite registrar **productos**, **bebidas** y **clientes**, además de listarlos mediante un menú interactivo en consola.

---

## 📂 Estructura del proyecto
estaurante_app/
├── modelos/
│   ├── init.py
│   ├── producto.py
│   ├── bebida.py
│   └── cliente.py
├── servicios/
│   ├── init.py
│   └── restaurante.py
├── main.py
└── README.md

---

---

## 🧩 Responsabilidad de cada clase
- **Producto (producto.py):** Clase base que representa un producto genérico del restaurante.  
- **Bebida (bebida.py):** Clase hija de `Producto`, especializada en bebidas, con atributos adicionales como tamaño o presentación.  
- **Cliente (cliente.py):** Clase independiente que representa a los clientes del restaurante.  
- **Restaurante (restaurante.py):** Servicio que administra las colecciones de productos y clientes, validando duplicados y aplicando polimorfismo.  
- **main.py:** Contiene el menú interactivo y la interacción con el usuario mediante `input()`. No administra directamente las listas internas.

---

## 🔗 Relación entre Producto y Bebida
La clase **Bebida** hereda de **Producto** porque una bebida es un tipo específico de producto.  
Esto permite:
- Almacenar productos y bebidas en la misma lista.
- Aplicar el **Principio de Sustitución de Liskov (LSP)**: una instancia de `Bebida` puede sustituir a `Producto` sin alterar el funcionamiento del sistema.
- Usar polimorfismo: el método `mostrar_informacion()` se comporta distinto según si el objeto es `Producto` o `Bebida`.

---

## 📐 Principios aplicados
- **SRP (Single Responsibility Principle):**  
  Cada clase tiene una única responsabilidad: `Producto` define atributos de productos, `Bebida` especializa bebidas, `Cliente` representa clientes, y `Restaurante` administra las colecciones.  

- **OCP (Open/Closed Principle):**  
  El sistema está abierto a extensión (ej. agregar nuevas clases hijas de `Producto`) pero cerrado a modificación, ya que no requiere cambiar el código existente para admitir nuevas especializaciones.  

- **LSP (Liskov Substitution Principle):**  
  `Bebida` puede sustituir a `Producto` en cualquier colección o función, garantizando coherencia en el comportamiento del sistema.  

---

## 🚀 Instrucciones de ejecución
1. Clonar el repositorio:
   ```bash
   git clone https://github.com/usuario/restaurante_app.git
   cd restaurante_app
