# Sistema de Gestión de Restaurante

**Estudiante:** Ronny Yalama  
**Asignatura:** Programación Orientada a Objetos – Semana 4  

## Descripción del sistema
Este proyecto es un sistema básico en Python para gestionar un restaurante llamado **El Buen Sabor**. Permite registrar productos en el menú (platos, bebidas y postres), registrar clientes, tomar pedidos verificando que el producto esté disponible y calcular el total a pagar de cada cliente. Todo se muestra de forma organizada en la consola.

## Estructura del proyecto
```text
├── restaurante_app/
│   ├── modelos/
│   │   ├── producto.py
│   │   └── cliente.py
│   ├── servicios/
│   │   └── restaurante.py
│   └── main.py
└── README.md
```
modelos/producto.py: Contiene la clase Producto, que representa un plato, bebida o postre con sus atributos (código, nombre, categoría, precio y disponibilidad).

modelos/cliente.py: Contiene la clase Cliente, que guarda los datos del cliente, su lista de pedidos y permite calcular el total a pagar.

servicios/restaurante.py: Contiene la clase Restaurante, que se encarga de administrar el menú, los clientes registrados y la toma de pedidos.

main.py: Es el archivo principal (punto de arranque) donde se importan las clases, se crean los objetos y se ejecuta el programa

## Cómo ejecutar el programa
1. Abrir la carpeta `restaurante_app` en Visual Studio Code o en una terminal.
2. Ejecutar el archivo principal con el comando:
   ```bash
   python main.py
   ```

## Reflexión
Modularizar el software y separar responsabilidades es muy importante porque hace que el código sea más ordenado, fácil de leer y de mantener. Al dividir el programa en carpetas como `modelos` (para los datos) y `servicios` (para la lógica de gestión), cada archivo cumple una función específica. Así, si en el futuro se necesita cambiar o agregar algo, se puede modificar una parte sin dañar el resto del sistema.
