"""
Instrucciones

Pedir cuántas facturas ingresará el usuario
Para cada una:
cliente
valor
tipo (normal o premium)

Descuentos

normal → 5%
premium → 10%
Calcular total de todas las facturas.
"""

quantity = int(input('¿Cuantas facturas ingresara?: '))
clients = []
total = 0
for q in range(quantity):
    try:
        name = input('¿Cuál es el nombre?: ')
        value = float(input('¿Cual es el valor?: '))
        type = int(input('¿Tipo: (1.normal o 2. premium)?: '))
        if(type == 1):
            offert = 5
        elif(type == 2):
            offert = 10
        else:
            print('Lo sentimos ha habido un error!')

        clients.append({
            'name': name,
            'value': value,
            'type': type,
            'offert': offert 
        })
    except IndexError:
        print('Lo sentimos ese valor no es valido intente nuevamente!')
        q = q-1
    except ValueError:
        print('Lo sentimos ese valor no es valido intente nuevamente!')
        q = q-1
print(f'Cantidad de clientes: {len(clients)}')
for c in clients:
    total += c['value']
    print(f'El cliente: {c['name']} tiene una factura por el valor de: {c['value']} con descuento es: {c['value'] * c['offert'] / 100}')

print(f'Total de facturas: {total}')