class persona:

    def __init__(self,identificacion,nombre,edad,telefono,ciudad):
        self.identificacion = identificacion
        self.nombre = nombre
        self.edad = edad
        self.telefono = telefono
        self.ciudad = ciudad
    def to_json(self):
        return self.__dict__
