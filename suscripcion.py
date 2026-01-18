# modelos/suscripcion.py

class Suscripcion:
    """CLASE BASE: Define la estructura general de una suscripción"""
    def __init__(self, usuario, precio_base):
        self.nombre_usuario = usuario
        # ENCAPSULAMIENTO: Atributo privado (__) para proteger el precio base
        self.__precio_base = precio_base 

    def obtener_precio(self):
        """Getter para acceder al atributo privado"""
        return self.__precio_base

    def mostrar_beneficios(self):
        """Método base para POLIMORFISMO"""
        return "Acceso estándar en 1 dispositivo."

    def calcular_costo_final(self):
        """Método base para cálculo de costo"""
        return self.__precio_base


class SuscripcionPremium(Suscripcion):
    """CLASE DERIVADA: Aplica HERENCIA"""
    def __init__(self, usuario, precio_base, incluye_4k=True):
        super().__init__(usuario, precio_base)
        self.incluye_4k = incluye_4k

    def mostrar_beneficios(self):
        """POLIMORFISMO: Sobrescribe el comportamiento del padre"""
        calidad = "Ultra HD 4K" if self.incluye_4k else "HD"
        return f"Acceso en 4 pantallas simultáneas con calidad {calidad}."

    def calcular_costo_final(self):
        """POLIMORFISMO: El premium tiene un recargo del 20%"""
        return self.obtener_precio() * 1.20


class SuscripcionEstudiante(Suscripcion):
    """CLASE DERIVADA: Segunda clase con HERENCIA"""
    def __init__(self, usuario, precio_base, universidad):
        super().__init__(usuario, precio_base)
        self.universidad = universidad

    def mostrar_beneficios(self):
        """POLIMORFISMO: Comportamiento único para estudiantes"""
        return f"Acceso estándar (Convenio: {self.universidad}). Incluye modo offline."

    def calcular_costo_final(self):
        """POLIMORFISMO: El estudiante tiene 50% de descuento"""
        return self.obtener_precio() * 0.50
    