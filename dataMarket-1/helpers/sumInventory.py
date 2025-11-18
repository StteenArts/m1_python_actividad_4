def sumInventory(products):
    total = 0
    for p in products:
        total = p['price'] * p['quantity']
    
    return total

def lastPrint(products, productsOff):
    ##Imprimir fuera del ciclo For
    print('********************************')
    print('********************************')
    print('********************************')
    print(f'Total de productos agregados en (No vencidos): {len(products)}')
    print('--------------------------------')
    print('*********************************')
    for p in products:
        print('--------------------------------')
        print(f'Nombre: {p['name']}')
        print(f'Precio: {p['price']}')
        print(f'Cantidad: {p['quantity']}')
        print(f'Valor Total: {p['quantity'] * p['price']}')
        print('--------------------------------')
    print('****************************************************')
    print('')
    print('--------------------------------')
    print(f'Total de productos agregados en (Vencidos): {len(products)-1}')
    print('--------------------------------')
    
    for pf in productsOff:
        print('--------------------------------')
        print(f'Nombre: {pf['name']}')
        print(f'Precio: {pf['price']}')
        print(f'Cantidad: {pf['quantity']}')
        print(f'Valor Total: {p['quantity'] * p['price']}')
        print('****************************')
    print('--------------------------------')
    print(f'Valor total del inventario: {sumInventory(productsOff)}') 
    print('****************************')