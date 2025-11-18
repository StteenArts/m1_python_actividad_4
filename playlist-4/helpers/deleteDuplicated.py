def duplicate(genders):
    duplicates = []
    for g in genders:
        count = genders.count(g)
        if(count > 1 and g not in duplicates):
            duplicates.append(g)
            genders.remove(g)
        else:
            break
    if(len(duplicates)>0):
        print(f'La cantidad de generos duplicados son: {len(duplicates)}')
        print(f'Generos duplicados: {duplicates}')

        
