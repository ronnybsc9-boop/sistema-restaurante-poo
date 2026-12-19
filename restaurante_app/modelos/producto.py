# Clase que representa un plato, bebida o postre del restaurante
class Producto:

    def __init__(self, codigo, nombre, categoria, precio, disponible=True):
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    # Método para cambiar si el producto está disponible o agotado
    def cambiar_disponibilidad(self, estado):
        self.disponible = estado

    # Método especial para mostrar el producto como texto
    def __str__(self):
        if self.disponible == True:
            estado = "Disponible"
        else:
            estado = "Agotado"
        return f"[{self.codigo}] {self.nombre} ({self.categoria}) - ${self.precio:.2f} | {estado}"