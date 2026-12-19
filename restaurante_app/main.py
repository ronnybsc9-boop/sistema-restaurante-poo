# Importamos las clases desde las carpetas modelos y servicios
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    # Creamos el objeto principal del restaurante
    mi_restaurante = Restaurante("El Buen Sabor", "Av. Amazonas y Patria")

    # Creamos los productos del menú
    plato1 = Producto("P01", "Seco de pollo", "Plato fuerte", 5.50)
    plato2 = Producto("P02", "Encebollado", "Plato fuerte", 4.00)
    bebida1 = Producto("B01", "Jugo de naranjilla", "Bebida", 1.75)
    postre1 = Producto("D01", "Tres leches", "Postre", 2.50, False)

    # Guardamos los productos en el restaurante
    mi_restaurante.registrar_producto(plato1)
    mi_restaurante.registrar_producto(plato2)
    mi_restaurante.registrar_producto(bebida1)
    mi_restaurante.registrar_producto(postre1)

    # Creamos y registramos dos clientes
    cliente1 = Cliente("1723456789", "Ana Pérez", "0991234567")
    cliente2 = Cliente("1798765432", "Carlos López", "0987654321")
    mi_restaurante.registrar_cliente(cliente1)
    mi_restaurante.registrar_cliente(cliente2)

    # Mostramos la información general y el menú
    print(mi_restaurante)
    mi_restaurante.mostrar_menu()

    # Tomamos los pedidos de los clientes
    print("\n--- Registrando pedidos ---")
    mi_restaurante.tomar_pedido(cliente1, plato1)
    mi_restaurante.tomar_pedido(cliente1, bebida1)
    mi_restaurante.tomar_pedido(cliente2, plato2)
    mi_restaurante.tomar_pedido(cliente2, postre1)

    # Mostramos los clientes y cuánto debe pagar cada uno
    mi_restaurante.mostrar_clientes()
    print(f"\nTotal a pagar de {cliente1.nombre}: ${cliente1.calcular_total():.2f}")
    print(f"Total a pagar de {cliente2.nombre}: ${cliente2.calcular_total():.2f}")


# Punto de inicio del programa
if __name__ == "__main__":
    main()