from helpers.average import averages

"""
Instrucciones

Preguntar cuántos estudiantes
Para cada uno, pedir 3 notas (0.0 a 5.0)
Salida

Calcular promedio individual
Mostrar “Aprobado” o “Reprobado”
"""
students = []
number = int(input('¿Cuantos estudiantes son?: '))
while True:
    try:
        for n in range(number):
            while True:
                print('---------------------------------------------------')
                note1 = float(input(f'Primera nota del estudiante {n+1}: '))
                print('---------------------------------------------------')
                note2 = float(input(f'Segunda nota del estudiante {n+1}: '))
                print('---------------------------------------------------')
                note3 = float(input(f'Tercera nota del estudiante {n+1}: '))
                print('\n')

                if(note1 <= 5 and note2 <=5 and note3 <= 5):
                    students.append({
                        'student': n+1,
                        'note_1': float(note1),
                        'note_2': float(note2),
                        'note_3': float(note3),
                    })
                    break

                else:
                    print('Valor no valido, Intente nuevamente!')
                    continue
        averages(students)
        break
    except ValueError:
        print('Porfavor digite numeros [1,2,3] solamente. Intente nuevamente!')
        continue