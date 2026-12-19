# Clase que representa a un cliente del restaurante
class Cliente:

    def __init__(self, cedula, nombre, telefono):
        self.cedula = cedula
        self.nombre = nombre
        self.telefono = telefono
        self.pedidos = []  # Lista para guardar lo que pide el cliente

    # Método para agregar un producto al pedido del cliente
    def agregar_pedido(self, producto):
        if producto.disponible == True:
            self.pedidos.append(producto)
            return True
        else:
            return False

    # Método para sumar el precio de todos los productos pedidos
    def calcular_total(self):
        total = 0
        for producto in self.pedidos:
            total = total + producto.precio
        return total

    # Método especial para mostrar los datos del cliente como texto
    def __str__(self):
        return f"Cliente: {self.nombre} | Cédula: {self.cedula} | Teléfono: {self.telefono} | Pedidos: {len(self.pedidos)}"