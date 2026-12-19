class Restaurante:
    """Administra el menú, los clientes y los pedidos del restaurante."""

    def __init__(self, nombre, direccion):
        self.nombre = nombre
        self.direccion = direccion
        self.menu = []
        self.clientes = []

    def registrar_producto(self, producto):
        self.menu.append(producto)

    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    def mostrar_menu(self):
        print(f"\n--- Menú de {self.nombre} ---")
        for producto in self.menu:
            print(producto)

    def mostrar_clientes(self):
        print(f"\n--- Clientes registrados en {self.nombre} ---")
        for cliente in self.clientes:
            print(cliente)

    def tomar_pedido(self, cliente, producto):
        """Asigna un producto a un cliente si está disponible."""
        if cliente.agregar_pedido(producto):
            print(f"Pedido registrado: '{producto.nombre}' para {cliente.nombre}.")
        else:
            print(f"No se pudo agregar '{producto.nombre}': producto agotado.")

    def __str__(self):
        return (
            f"Restaurante: {self.nombre} | Dirección: {self.direccion} "
            f"| Productos: {len(self.menu)} | Clientes: {len(self.clientes)}"
        )