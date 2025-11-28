class Contacte:
    idioma = 'cs'
    @property
    def nombre(self):
        return self.__nombre

    @property
    def telefono(self):
        return self.__telefono

    @property
    def cuenta_correo(self):
        return self.__cuenta_correo


    def __init__(self, nombre, telefono, cuenta_correo):
        self.nombre = nombre
        self.telefono = telefono
        self.cuenta_correo = cuenta_correo

    @nombre.setter
    def nombre(self, valor):
        self.__nombre = valor

    @telefono.setter
    def telefono(self, valor):
        valid = Contacto.validarTelefono(valor)
        if valid == 0:
            self.__telefono = valor
        else:
            valor = ''
            raise ValueError('El telefono no es correcto')

    @cuenta_correo.setter
    def cuenta_correo(self, valor):
        compro = Contacto.validarCuentaCorreo(valor)
        if compro > 0:
            self.__cuenta_correo = valor
        else:
            valor = ''
            raise ValueError('El correo no es correcto')

    @staticmethod
    def validarCuentaCorreo(cc):
        return cc.find('@')

    @staticmethod
    def validartelefono(tel):
        int(tel)
        if len(tel) == 9:
            return 0
        else:
            return -1
    
    @classmethod    
    def cambiar_idioma(cls, idioma):
        if idioma in ['cs','va','en']:
            cls.idioma = idioma
        else:
            raise ValueError('Idioma incorrecto LoL')

    def imprimir(self):
        return 'Contacto:\n' \
            f"nombre --> {self.nombre}\n" \
            f"telefono --> {self.telefono}\n" \
            f"cuenta_correo --> {self.cuenta_correo}\n" \
            f"idioma --> {Contacte.idioma}\n"