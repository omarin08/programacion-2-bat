class Persona:

    @property
    def dni(self):
        return self.__dni

    @property
    def nombre(self):
        return self.__idioma

    @property
    def idioma(self):
        return self.__nombre

    def __init__(self, nombre, idioma, dni):
        self.dni = dni
        self.nombre = nombre
        self.idioma = idioma
    
    @dni.setter
    def dni(self,dni):
        if (self.dni_es_correcto(dni) == 0):
            self.__dni = dni
        else:
            self.__dni = ''
            raise ValueError('Formato incorrecto del DNI')

    @nombre.setter
    def nombre(self,valor):
        self.__nombre = valor

    @idioma.setter
    def idioma(self,valor):
        if valor in ['ca', 'es', 'en']:
            self.__idioma = valor
        else: 
            raise ValueError('Valor idioma es incorrecto.')


    def __str__(self):
        return self.imprimir()

    def __eq__(self,altre):
        return self.dni == altre.dni  

    def imprimir(self):
        return f'Dni: {self.dni}, nombre: {self.nombre}, idioma propi: {self.idioma}'

    @staticmethod

    def dni_es_correcto(dni):
        letras = 'TRWAGMYFPDXBNJZSQVHLCKE'
        if len(dni)!=9:
            return -1
        else:
            letra = dni[8]
            num = int(dni[:8])
            if letra.upper() != letras[num % 23]:
                return -1
            else:
                return 0