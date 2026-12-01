frutas = ['pera', 'manzana', 'uva', 'naranja']

buscada = 'naranja'

for i in range(len(frutas)):
    if frutas[i] == buscada:
        print(f'La fruta buscada es la {buscada} y su índice es {i+1}')