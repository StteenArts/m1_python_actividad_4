from helpers.showMessage import list, off
from helpers.sumInventory import sumInventory, lastPrint

# Productos no vencidos
products = []
# Productos vencidos
productsOff = []

while True:
    try:
        print('')
        print('--------------------------------')
        quantity = int(input('Coloque la cantidad de productos a añadir: '))

        for q in range(quantity):
            print('--------------------------------')
            print('Escriba el nombre del producto:')
            name = input('')
            print('--------------------------------')
            print('Escriba el precio del producto:')
            price = float(input(''))
            print('--------------------------------')
            print('Escriba la cantidad del producto:')
            quantity = int(input(''))
            
            while True:
                try:
                    if(price <= 0):
                        price = float(input('Porfavor ingrese un precio mayor a 0: '))
                        continue
                    elif(quantity <= 0 ):
                        quantity = int(input('Porfavor ingrese una cantidad mayor a 0: '))
                        continue
                    else:
                        break
                except ValueError:
                    print('Valor invalido porfavor invente nuevamente')
                    continue

            print('--------------------------------')
            print('¿Esta vencido? Si / No:')
            off = input('').lower()
            product = {
                'name': name,
                'price': float(price),
                'quantity': int(quantity),
                'off': off,
            }
            if(product['off'] == 'si'):
                productsOff.append(product)
                off(product)

            else:
                products.append(product)
                list(product)

    except ValueError:
            print('Valor invalido porfavor invente nuevamente')
            print(ValueError)
            continue
    lastPrint(products, productsOff)        
    break

