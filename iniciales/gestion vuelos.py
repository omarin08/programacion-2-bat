##############################################
# UNIDAD 2 - Ejercicio OBLIGATORIO           #
# Lista de vuelos del aeropuerto de Valencia #
##############################################

#Datos iniciales
lista = []
lista.append({'número':'2020-01', 'origen':'Valencia', 'destino':'Menorca', 'día':'15-08', 'clase':'turista'})
lista.append({'número':'2020-02', 'origen':'Valencia', 'destino':'Tenerife', 'día':'20-08', 'clase':'turista'})
lista.append({'número':'2020-03', 'origen':'París', 'destino':'Valencia', 'día':'15-08', 'clase':'primera'})
lista.append({'número':'2020-04', 'origen':'Atenas', 'destino':'Valencia', 'día':'20-08', 'clase':'primera'})

#Mensajes de información comunes
listavacia = "No existen vuelos."
noexistevuelo = "El número de vuelo no existe"

while True:
    #Mostramos el menú y solicitamos la operación al usuario
    opcion = ''
    while opcion not in ['1', '2', '3', '4', '5', '0']:
        print()
        print("=======================================")            
        print("   VUELOS DEL AEROPUERTO DE VALENCIA   ")
        print("=======================================")
        print(" 1 - Imprimir todos los vuelos")
        print(" 2 - Buscar un número de vuelo")
        print(" 3 - Buscar vuelo por clave")
        print(" 4 - Añadir vuelo nuevo")
        print(" 5 - Borrar vuelo por número")
        print(" 0 - SALIR ")
        print("-----------------------------")    
        opcion = input("Dame la opción: ")
        print()

    #Respondemos a la opción seleccionada    
    match opcion:  
        case '1':
        #Imprimir todos los vuelos
        
            print('DATOS DE LOS VUELOS:')
            if len(lista) == 0:
                print(listavacia)
                continue
            for vuelo in lista:
                for k,v in vuelo.items():
                    print(f'{k}: {v}', end = ", ")
                print()

        case '2':
        #Buscar un nº de vuelo
        
            print('BUSCAR VUELO POR Nº:')
            if len(lista) == 0:
                print(listavacia)
                continue
            nvuelo = input("Número de vuelo: ")
            vueloEncontrado = False
            for vuelo in lista:
                if vuelo['número'] == nvuelo:
                    print('Datos del vuelo:')
                    for k,v in vuelo.items():
                        print(f'{k}: {v}', end = ", ")
                    print()
                    vueloEncontrado = True
            if not vueloEncontrado:        
                print(noexistevuelo)

        case '3': 

        #Buscar vuelo por clave
        
            print('BUSCAR VUELO POR CLAVE:')
            if len(lista) == 0:
                print(listavacia)
                continue
            clave = input("Clave: ")
            existeClave = False
            for vuelo in lista:
                if clave in vuelo:
                    existeClave = True
                    break
            if not existeClave:
                print('Lo siento pero la clave no existe.')
                continue
            valor = input("Valor: ")
            existeVuelo = False
            for vuelo in lista:
                if vuelo[clave] == valor:
                    print('Datos del vuelo:')
                    for k,v in vuelo.items():
                        print(f'{k}: {v}', end = ", ")
                    print()
                    existeVuelo = True
            if not existeVuelo:
                print(f'No existen datos para ({clave} = {valor}).')

        case '4': 

        #Añadir vuelo nuevo

            print('AÑADIR NUEVO VUELO:')
            vuelo = {}
            vuelo['número'] = input('Número: ')
            vuelo['origen'] = input('Origen: ')
            vuelo['destino'] = input('Destino: ')
            vuelo['día'] = input('Día (dd-mm): ')
            vuelo['clase'] = input('Clase: ')            
            lista.append(vuelo)
            print(f'Vuelo nº {vuelo["número"]} añadido.')

        case '5': 

        #Borrar vuelo por nº

            print('BORRAR VUELO:')
            if len(lista) == 0:
                print(listavacia)
                continue
            nvuelo = input("Número de vuelo: ")
            vuelo = False
            for infovuelo in lista:
                if infovuelo['número'] == nvuelo:
                    vuelo = infovuelo
                    break
            if not vuelo:        
                print(noexistevuelo)
                continue
            lista.remove(vuelo)
            print(f'Vuelo nº {nvuelo} eliminado.')
        case '0':
            break
    
print("Hasta pronto")