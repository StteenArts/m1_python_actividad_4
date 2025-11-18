"""
2. Cine — Clasificar películas según duración
Instrucciones

Preguntar cuántas películas hay
Ingresar la duración de cada una
Clasificación

< 100 min → “Corta”
100–150 min → “Media”
150 min → “Larga”

Guardar y mostrar lista con etiquetas.
"""
durations = []
while True:
    try:
        count = int(input('¿Números de peliculas a promediar?: '))
        for c in range(count):
            print('**********************************************')
            time = int(input(f'¿Cual es la duración de la peli {c} ?: '))
            print('**********************************************')
            if(time <= 99 and time > 0):
                durations.append({
                    'name': c,
                    'time': time,
                    'type': 'Corta'
                })
            elif(time >= 100 and time <= 150):
                durations.append({
                    'name': c,
                    'time': time,
                    'type': 'Media'
                })
            elif(time > 150):
                durations.append({
                    'name': c,
                    'time': time,
                    'type': 'Larga'
                })
            print('\n')
            print(f'Cantidad de peliculas: {len(durations)}')
        for d in durations:
            print('***************************')
            print(f'La pelicula: {d['name']}')
            print('---------------------------------------')
            print(f'Tiene una duración de: {d['time']} ')
            print('---------------------------------------')
            print(f'El tipo de pelicula es: {d['type']} ')
            print('---------------------------------------')
            print('***********************************************')
        break
    except ValueError:
        print(f'No valido {ValueError}: Intente Nuevamente')
        continue
    except IndexError:
        print(f'El valor {IndexError} es demaciado grande para ser almacenado')