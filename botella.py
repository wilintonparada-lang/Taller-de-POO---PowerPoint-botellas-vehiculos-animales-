# 1. Crear Clase
class Botella:
    # 2. Crear Método Constructor
    def __init__(self, material, capacidad, color):
        # 3. Crear Atributos
        self.material = material
        self.capacidad = capacidad
        self.color = color
    # 4. Crear Métodos
    def describir(self):
        return f"La botella es de {self.material}, tiene {self.capacidad} ml y es de color {self.color}."
    def llenar(self):
        return "La botella ha sido llenada."
    def vaciar(self):
        return "La botella se ha vaciado."
# 5. Llamar al objeto
botella1 = Botella("Plástico", 600, "Transparente")
# 6. Llamar métodos
print(botella1.describir())
print(botella1.llenar())
print(botella1.vaciar())