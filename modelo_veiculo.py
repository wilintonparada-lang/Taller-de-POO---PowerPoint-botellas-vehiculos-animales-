# 1. Crear Clase
class Vehiculo:
    # 2. Crear Método Constructor (__init__)
    def __init__(self, modelo, color, motor, puertas, pasajeros, combustible):
        # 3. Crear Atributos
        self.modelo = modelo
        self.color = color
        self.motor = motor
        self.puertas = puertas
        self.pasajeros = pasajeros
        self.combustible = combustible
    # 4. Crear Métodos
    def arrancar(self):
        return f"El vehículo {self.modelo} ha arrancado."
    def apagar(self):
        return f"El vehículo {self.modelo} se ha apagado."
    def acelerar(self):
        return f"El vehículo {self.modelo} está acelerando."
    def frenar(self):
        return f"El vehículo {self.modelo} está frenando."
    def direccionar(self, lado):
        return f"El vehículo gira hacia la {lado}."
    def informacion(self):
        return (
            f"Modelo: {self.modelo}\n"
            f"Color: {self.color}\n"
            f"Motor: {self.motor}\n"
            f"Puertas: {self.puertas}\n"
            f"Capacidad Pasajeros: {self.pasajeros}\n"
            f"Combustible: {self.combustible}"
        )
# 5. Crear objeto
carro1 = Vehiculo("BMW 120i", "Negro", "2.0 Turbo", 2, 4, "Gasolina")
# 6. Llamar Métodos
print(carro1.informacion())
print(carro1.arrancar())
print(carro1.acelerar())
print(carro1.direccionar("derecha"))
print(carro1.frenar())
print(carro1.apagar())