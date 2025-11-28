while True:
    print('--------------------------------')
    print('VUELOS DEL AERPUERTO DE VALENCIA')
    print('--------------------------------')
    lista = [
    {'Número': '2020-01','Origen': 'Valencia','Destinació': 'Menorca','Día': '15-08','Clase': 'turista'},
    {'Número': '2020-02','Origen': 'València','Destinació': 'Tenerife','Día': '20-08','Clase': 'turista'},
    {'Número': '2020-03','Origen': 'París','Destinació': 'València','Día': '15-08','Clase': 'primera'},
    {'Número': '2020-04','Origen': 'Atenes','Destinació': 'València','Día': '20-08','Clase':'primera'}
    ]
    print('1 - Imprimir todos los vuelos')
    print('2 - Buscar un numero de vuelo')
    print('3 - Buscar vuelo por clave')
    print('4 - Buscar vuelo nuevo')
    print('5 - Buscar vuelo por numero')
    print('0 - SALIR')
    opcion = int(input('Dame la opcion: '))
    print()
    if opcion == 1:
        print('DATOS DEL VUELO')
        if len(lista) == 0:
            print('¡¡Error, no hay nada!!')
            continue
        for vuelo in lista:
            for k,v in vuelo.items():
                print(f'{k}:{v}', end= ', ')
            print()
    elif opcion == 2:
        if len(lista) == 0:
            print('¡¡Error, no hay nada!!')
            continue
            nvuelo = input('Dime un numero de vuelo: ')
        vueloencontrado = False
        for vuelo in lista:
            if vuelo['Número'] == nvuelo:
                for k,v in vuelo.items():
                    print(f'{k}:{v}', end= ', ')
            else:
                    print('El numero de vuelo no existe')
    elif opcion == 3:
        if len(lista) == 0:
            print('¡¡Error, no hay nada!!')
            continue
        clave = input('BUSCAR VUELO POR CLAVE: ')
        existeclave = False
        for vuelo in lista:
            if clave in vuelo:
                existeclave = True
                break
        if not existeclave:
            print('Lo siento pero la clave no existe')
            continue
        valor = input('valor: ')
        existevuelo = False
        for vuelo in lista:
            if vuelo[clave] == valor:
                print('Datos del vuelo: ')
                for k,v in vuelo.items:
                    print(f'{k}:{v}', end= ', ')
                print()
                existevuelo = True
            if not existevuelo:
                print(f'No existen datos para ({clave} = {valor}).')
    elif opcion == 4:
        print('Añadir vuelo: ')
        vuelo = {}
        vuelo['Número'] = input('Número: ')
        vuelo['Origen'] = input('Origen: ')
        vuelo['Destinació'] = input('Destinació: ')
        vuelo['Día'] = input('Día: ')
        vuelo['clase'] = input('clase: ')
        lista.append(vuelo)
        print(f'')        
    else:
        break

print("Hasta pronto lol")