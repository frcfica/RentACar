from vehiculo import Vehiculo

class AutoSuv(Vehiculo):
    def __init__(self, modelo_elegido):
        self.catalogo = {
            "Yaris": {"marca": "Toyota", "cap": 5, "trac": "2WD", "rend": 15.5, "precio": 40000},
            "Tucson": {"marca": "Hyundai", "cap": 5, "trac": "2WD", "rend": 12.0, "precio": 65000}
        }
        datos = self.catalogo[modelo_elegido]
        super().__init__(datos["marca"], modelo_elegido, datos["cap"], datos["trac"], datos["rend"])
        self.set_precio_diario(datos["precio"])

    def calcular_cotizacion(self, dias):
        total = self.get_precio_diario() * dias
        if dias > 7:
            total = total - (total * 0.10)
        return total

class Camioneta(Vehiculo):
    def __init__(self, modelo_elegido):
        self.catalogo = {
            "Hilux": {"marca": "Toyota", "cap": 5, "trac": "4x4", "rend": 10.5, "precio": 85000},
            "L200": {"marca": "Mitsubishi", "cap": 5, "trac": "4x4", "rend": 11.0, "precio": -5000} 
        }
        self.seguro_4x4_diario = 22000 
        datos = self.catalogo[modelo_elegido]
        super().__init__(datos["marca"], modelo_elegido, datos["cap"], datos["trac"], datos["rend"])
        self.set_precio_diario(datos["precio"])

    def calcular_cotizacion(self, dias):
        return (self.get_precio_diario() + self.seguro_4x4_diario) * dias

class Camion(Vehiculo):
    def __init__(self, modelo_elegido):
        self.catalogo = {
            "Fighter": {"marca": "Mitsubishi", "cap": 3, "trac": "4x2", "rend": 6.0, "precio": 140000},
            "NQR": {"marca": "Chevrolet", "cap": 3, "trac": "4x2", "rend": 7.5, "precio": 130000}
        }
        self.impuesto_carga = 45000
        datos = self.catalogo[modelo_elegido]
        super().__init__(datos["marca"], modelo_elegido, datos["cap"], datos["trac"], datos["rend"])
        self.set_precio_diario(datos["precio"])

    def calcular_cotizacion(self, dias):
        return (self.get_precio_diario() * dias) + self.impuesto_carga

class Transporte(Vehiculo):
    def __init__(self, modelo_elegido):
        self.catalogo = {
            "Sprinter": {"marca": "Mercedes", "cap": 15, "trac": "2WD", "rend": 9.0, "precio": 150000},
            "Crafter": {"marca": "Volkswagen", "cap": 12, "trac": "2WD", "rend": 9.5, "precio": 145000}
        }
        self.recargo_pasajero = 5000 
        datos = self.catalogo[modelo_elegido]
        super().__init__(datos["marca"], modelo_elegido, datos["cap"], datos["trac"], datos["rend"])
        self.set_precio_diario(datos["precio"])

    def calcular_cotizacion(self, dias):
        return (self.get_precio_diario() * dias) + (self.capacidad_personas * self.recargo_pasajero)