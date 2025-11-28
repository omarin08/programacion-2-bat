lista = ['mario','mafalda','luigi','esther','heidi','songoku','beauty','beast']
while True:
    print()
    print('JUGADOR ON-LINE')
    print("1 - Llega un jugador nuevo")
    print("2 - Se va un jugador")
    print("3 - FIN")
    opcion = int(input('Dame la opción: '))
    if opcion == 1:
        nuevo = input('dime el nombre del nuevo jugador: ')
        lista += [nuevo]
        print(f'{nuevo}, BIENVENIDO AL JUEGO')
        print(lista)
    elif opcion == 2:
        print(f'el jugador {lista[0]} abandona el juego')
        del lista[0]
        print(lista)
    elif opcion == 3:
        print(lista)
        break
    else:
        print('!!ERROR¡¡')