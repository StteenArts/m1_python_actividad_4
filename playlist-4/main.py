from helpers.deleteDuplicated import duplicate
"""
. Playlist — Detectar géneros repetidos
Instrucciones

Preguntar cuántas canciones ingresará
Ingresar cada género musical
Objetivo

Encontrar géneros repetidos sin duplicarlos en la salida
"""

while True:
    genders = []
    try:
        number = int(input('¿# de Canciones a agregar?: '))
        for n in range(number):

            gender = input(f'¿Cual es el género de la canción {n+1}: ').strip().lower()
            genders.append(gender)

        for g in genders:
            duplicate(genders)
            

        print('**************************************************')
        print(f'La cantidad de generos agregadas {len(genders)}')
        print('**************************************************')

        for g in genders:
            print('-------------------------------------------------------')
            print(f'Canción #{genders.index(g)+1}')
            print(f'Genero: {g}')
            print('')
            print('-------------------------------------------------------')
    except ValueError:
        print('-------------------------------------------------------')
        print('Lo sentimos ese valor no es valido. Intente nuevamente')
        print('-------------------------------------------------------')
        continue