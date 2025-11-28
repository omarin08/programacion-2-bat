class Vuelo:
    def __init__(self, origen, destino, dia, clase = 'turista'):
        self.origen = origen
        self.destino = destino
        self.dia = dia
        self.clase = clase
    

    def __str__(self):
        return  f"origen --> {self.origen} - destino --> {self.destino} - dia --> {self.dia} - clase --> {self.clase}"

    def __eq__(self, otro):
            return self.clase == otro.clase



    def imprimir(self):
        return 'Datos del vuelo:\n' \
        f"origen --> {self.origen}\n" \
           f"destino --> {self.destino}\n" \
           f"dia --> {self.dia}\n" \
           f"clase --> {self.clase}\n"