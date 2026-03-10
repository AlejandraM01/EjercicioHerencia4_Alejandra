from clases.Herencia1.Animal import Animal

class pez(Animal):
    def __init__(self, especie, nombre, aletas):
        super().__init__(especie, nombre)
        self.aletas = aletas
    
    def __str__(self):
        return super().__str__() + " " + str(self.aletas)
    
    def Nadar(self):
        print("Nadando...")