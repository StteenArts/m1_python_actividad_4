"""
Instrucciones

Ingresar cantidad de paquetes
Por cada uno escoger tipo:
normal
express
urgente
Objetivo

Contar cuántos hay de cada tipo
"""
types = {"normal": 0, "express": 0, "urgente": 0, "objetivo": 0}
try:
    packs = int(input('¿Cantidad de paquetes?: '))

    print(f'Tipos de paquetes')
    print('1. Normal')
    print('2. Express')
    print('3. Urgente')
    print('4. Objetivo')
    for p in range(packs):
        option = int(input(f'Tipo del paquete #{p+1}(1. normal/2. express/3. urgente/4. Urgente): '))

        if(option == 1):
            types['normal'] += 1
        elif(option == 2):
            types['express'] += 1
        elif(option == 3):
            types['urgente'] += 1
        elif(option == 4):
            types['objetivo'] += 1
        elif(option >= 5):
            print('Lo sentimos ese valor no es valido, Invente nuevamente!')
            p -= 1  

    print(f'Cantidad de paquetes Normal: {types['normal']}')
    print(f'Cantidad de paquetes Express: {types['express']}')
    print(f'Cantidad de paquetes Express: {types['urgente']}')
    print(f'Cantidad de paquetes Obejtivo: {types['objetivo']}')

except ValueError:
    print('Porfavor oprima un valor valido')