class Vehiculo:
    def __init__(self, marca, modelo, capacidad_personas, tipo_traccion, rendimiento_kml):
        self.marca = marca
        self.modelo = modelo
        self.capacidad_personas = capacidad_personas
        self.tipo_traccion = tipo_traccion
        self.rendimiento_kml = rendimiento_kml
        self.__precio_diario = 0

    def get_precio_diario(self):
        return self.__precio_diario

    def set_precio_diario(self, valor):
        if valor <= 0:
            print("\n[ALERTA] El valor de arriendo ingresado no es valido (<= 0).")
            print("Asignando tarifa base por defecto de $45000...\n")
            self.__precio_diario = 45000
        else:
            self.__precio_diario = valor

    def calcular_cotizacion(self, dias):
        pass