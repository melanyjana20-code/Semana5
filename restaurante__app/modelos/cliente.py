class Cliente:
    def __init__(self, nombre_completo: str, mesa_asignada: int, es_cliente_frecuente: bool):
        self.nombre_completo: str = nombre_completo
        self.mesa_asignada: int = mesa_asignada
        self.es_cliente_frecuente: bool = es_cliente_frecuente

    def __str__(self) -> str:
        tipo = "Frecuente" if self.es_cliente_frecuente else "Regular"
        return f"Cliente: {self.nombre_completo} | Mesa: {self.mesa_asignada} | Tipo: {tipo}"