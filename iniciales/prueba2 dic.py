dic1 = {'origen':'Valencia', 'destinación':'Menorca', 'dia':'15-08', 'clase': 'turista'}
while True:877777777777777777
    print('GESTIÓN DE UN VUELO')
    preg1 =print("1 - Imprimir datos vuelo")
    preg2 =print("2 - Imprimir un valor")
    preg3 =print("3 - añadir <pasajeros>")
    preg4 =print("4 - Imprimir claves")
    preg5 =print("5 - Borrar clave")
    preg6 =print("0 - SALIR")
    opcion = int(input('dame la opcion: '))
    if opcion == 1:
        print(dic1)
    elif opcion == 2:
        opcion2 = input('¿Qué clave quieres consultar? ')
        if opcion2 in dic1:
            j = dic1.get(opcion2)
            print(j)
        else:
            print('¡¡Esa clave no existe!!')
    elif opcion == 3:
        pas = input('¿Dime el número de pasajeros? ')
        dic1.update({'pasajeros':pas})
    elif opcion == 4:
        print(dic1.keys())
    elif opcion == 5:
        borrar = input('Dime la clave que quieres borrar: ')
        if borrar in dic1:
            del dic1[borrar]
        else:
            print(f"¡¡ERROR¡¡ {borrar} no existe.")
    elif opcion == 0:
        print('El programa acaba')
        break
    else:
        print("NO EXISTE TONTOLAVA")