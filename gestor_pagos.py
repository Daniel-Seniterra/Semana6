class GestorPagos:
    """CLASE DE SERVICIO: Procesa la lógica de cobro de forma independiente"""
    
    @staticmethod
    def generar_factura(suscripcion):
        """
        Este método demuestra POLIMORFISMO: No importa qué tipo de suscripción reciba,
        siempre llama a los mismos métodos y cada objeto responde a su manera.
        """
        total = suscripcion.calcular_costo_final()
        print(f"--- DETALLE DE FACTURACIÓN ---")
        print(f"Usuario:    {suscripcion.nombre_usuario}")
        print(f"Beneficios: {suscripcion.mostrar_beneficios()}")
        print(f"Total:      ${total:.2f}")
        print("-" * 30)