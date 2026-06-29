from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def ejecutar_sistema():
    mi_restaurante = Restaurante()
    plato_principal = Producto("Asado de Borrego", 10.50, True)
    bebida_fria = Producto("Jugo Natural de Naranja", 1.75, True)

    # Registrar productos
    mi_restaurante.agregar_producto(plato_principal)
    mi_restaurante.agregar_producto(bebida_fria)

    # Crear instancias de clientes
    cliente_uno = Cliente("Melany Sambrano", 4, True)

    # Registrar clientes
    mi_restaurante.agregar_usuario(cliente_uno)

    # Mostrar la información registrada en la consola
    print("--- MENÚ DEL RESTAURANTE ---")
    mi_restaurante.mostrar_productos()  # <- ¡Ahora sí corregido!

    print("\n--- CLIENTES ---")
    mi_restaurante.mostrar_usuarios()

if __name__ == "__main__":
    ejecutar_sistema()