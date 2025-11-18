def calculate(vehicles, vHour, vPart):
    
    for v in vehicles:
        totalH = v['hour'] * vHour
        totalP = v['part'] * vPart
        print('**************************************************')
        print(f'Vehiculo {v['vehicle']} tiene lo siguiente:')
        print(f'Horas Totales: {v['hour']}')
        print(f'Partes a cambiar: {v['part']}')

        if(v['hour'] > 10 or v['part'] > 4):
            print(f'Horas: {v['hour']} total a pagar: {totalH}')
            print(f'Cantidad de partes {totalP}, Total a pagar: {totalP}')
            print(f'El tipo es: ¡COMPLEJA!')
        else:
            print(f'Horas: {v['hour']} total a pagar: {totalH}')
            print(f'Cantidad de partes {totalP}, Total a pagar: {totalP}')
            print('Sin mucha complejida')