def averages(students):
    for s in students:
        notes = [s['note_1'], s['note_2'], s['note_3']]
        average = sum(notes) / len(notes)
        print('**************************************************')
        print(f'Estudiante {s['student']} tiene las siguientes notas:')
        print(f'Nota 1: {s['note_1']}')
        print(f'Nota 2: {s['note_2']}')
        print(f'Nota 3: {s['note_3']}')
        if(average == 5):
            print(f'El promedio ha sido de {average}')
            print(f'Felicidades tu has sido ¡APROBADO!')
            print('**************************************************')
        elif(average >= 3):
            print(f'El promedio ha sido de {average}')
            print(f'Felicidades has ¡APROBADO!..... Por poco')
            print('**************************************************')
        else:
            print(f'El promedio ha sido de {average}')
            print(f'Has sido ¡REPROBADO!')
            print('**************************************************')
