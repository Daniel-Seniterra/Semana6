# main.py
from modelos.suscripcion import Suscripcion, SuscripcionPremium, SuscripcionEstudiante
from servicios.gestor_pagos import GestorPagos

def ejecutar_sistema():
    # 1. Instanciamos las clases (Creación de objetos)
    base = Suscripcion("Ana López", 10.0)
    premium = SuscripcionPremium("Roberto Gómez", 10.0, incluye_4k=True)
    estudiante = SuscripcionEstudiante("Lucía Pérez", 10.0, "U. Nacional")

    # 2. Agrupamos en una lista para demostrar el polimorfismo en un ciclo
    catalogo = [base, premium, estudiante]

    print("=== PLATAFORMA DE STREAMING - INICIO DE SISTEMA ===\n")
    
    # 3. Demostración de funcionamiento
    for item in catalogo:
        GestorPagos.generar_factura(item)

if __name__ == "__main__":
    ejecutar_sistema()