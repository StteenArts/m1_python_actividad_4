from helpers.complex import calculate
"""
Instrucciones

Preguntar cuántos vehículos
Por cada uno pedir:
horas de trabajo
piezas cambiadas
Reglas

valor hora = $20.000
valor pieza = $50.000
Si horas > 10 o piezas > 4 → “Compleja”
Mostrar costo por vehículo + complejidad.
"""
vehicles = []
vParts = 50000
vHours = 20000
try:
    count = int(input('¿Cuantos vehiculos?: '))
    for c in range(count):
        try:
            hours = float(input(f'¿Cuantas Horas? Vehiculo {c+1}: '))
            parts = int(input(f'¿Cuantas piezas a cambiar? Vehiculo {c+1}: '))
            if(hours == 0 or hours < 0):
                print('Debe digitar un numero superior a 0')
                hours = int(input(f'¿Cuantas Horas? {c+1}: '))
                continue
            elif(parts == 0 or parts < 0):
                print('Debe digitar un numero superior a 0')
                parts = input(f'¿Cuales son las piezas cambias? {c+1}: ')     
                continue
            else:
                vehicles.append({
                    'vehicle': c+1,
                    'hour':hours,
                    'part':parts
                })     
        except IndexError:
            print('Lo sentimos ese valor no es valido!')      

    calculate(vehicles, vHours, vParts ) 

except ValueError:
    print('Lo sentimos ese valor no es valido, Intente Nuevamente!')