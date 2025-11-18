"""
Instrucciones

Preguntar cuántos empleados
Por cada uno:
nombre
ventas del mes (ingresar 3 números)
Regla

promedio ≥ 6 → “Excelente”
3 – 5.9 → “Bien”
< 3 → “Bajo rendimiento”
Mostrar nombre + calificación.
"""

quantity = int(input('¿Numero de empleados?: '))
employees = []

for q in range(quantity):
    solds = []
    name = input('Nombre del empledo: ')
    for i in range(3):
        sold = float(input('Ventas del: '))
        solds.append(sold)

    average = sum(solds) / 3
    employees.append([name, solds, average])

print(f'Total de empleados: {len(employees)}')
print('---------------------------------------')
for e in employees:
    if(e[2] >= 6):
        print(f'El empleado: {e[0]}')
        print(f'Tiene las siguientes ventas: {e[1]} => (Excelente!)')
        print(f'El promedio es de: {e[2]}')
        print('---------------------------------------')
    elif(e[2] <= 5.9  or e[2] > 3):
        print(f'El empleado: {e[0]}')
        print(f'Tiene las siguientes ventas: {e[1]}')
        print(f'El promedio es de: {e[2]} => (Bien)')
        print('---------------------------------------')
    elif(e[2] < 3):
        print(f'El empleado: {e[0]}')
        print(f'Tiene las siguientes ventas: {e[1]}')
        print(f'El promedio es de: {e[2]} => (Bajo Rendimiento)')  
        print('---------------------------------------')