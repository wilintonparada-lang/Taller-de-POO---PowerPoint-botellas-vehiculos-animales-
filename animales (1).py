class Animal:
    # 2. Crear Método Constructor
    def _init_(self, nombre, edad, habitat, dieta, tamaño, color):
        # 3. Crear Atributos
        self.nombre = nombre
        self.edad = edad
        self.habitat = habitat
        self.dieta = dieta
        self.tamaño = tamaño
        self.color = color
    # 4. Crear Métodos
    def moverse(self):
        return f"{self.nombre} se está moviendo."
    def comunicacion(self):
        return f"{self.nombre} está emitiendo sonidos para comunicarse."
    def reproduccion(self):
        return f"{self.nombre} está en proceso de reproducción."
    def alimentarse(self):
        return f"{self.nombre} está comiendo {self.dieta}."
    def adaptacion(self):
        return f"{self.nombre} se adapta a su entorno en el hábitat {self.habitat}."
    def instintos(self):
        return f"{self.nombre} está actuando por instinto."
    def descanso(self):
        return f"{self.nombre} está descansando."
    def sueño(self):
        return f"{self.nombre} está durmiendo."
    def interaccion_social(self):
        return f"{self.nombre} está interactuando con otros animales."