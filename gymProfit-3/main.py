"""
Instrucciones

El usuario ingresa cuántas semanas quiere registrar
Por cada semana: ingresar cuántos días entrenó
Reglas de puntos

≥ 5 días → +10 puntos
3 – 4 días → +5 puntos
< 3 días → +2 puntos
Mostrar total de puntos acumulados.
"""
planning = []
point = 0
total_points = 0
try:
    weeks = int(input('Ingrese número de semanas: '))
    for w in range(weeks):
        trainingDays = int(input(f'¿Cuántos días en la Semana {w+1}?: '))
        if(trainingDays >= 5):
            point = 10
        elif(trainingDays > 2 and trainingDays < 5):
            point = 5
        elif(trainingDays < 3):
            point = 2

        total_points += point

        planning.append({
            'semana': w,
            'days': trainingDays,
            'points': point
        })

    print('')
    print('***********************************')
    print(f'El total de semanas entrenadas es: {len(planning)}')
    for p in planning:
        print('')
        print('***********************************')
        print(f'Semana: {p['semana']+1}')
        print('***********************************')
        print(f'Dias entrenados en semana {p['semana']+1}: {p['days']}')
        print('***********************************')
        print(f'Puntos ganados semana {p['semana']+1}: {p['points']}')
    print('***********************************')
    print('-------------------------------------')
    print(f'Total de puntos acumulados: + {total_points}')
    print('-------------------------------------')
except ValueError:
    print('Valor invalido; Intente nuevamente!')