import requests

possibilidade=input('digite qual o seu id para verificarmos ')

resposta =  requests.get(f'https://68c941b9ceef5a150f641654.mockapi.io/Restaurante/{possibilidade}')

print(resposta.json())

pedido= input('digite o id do seu pedido para poder deletar')
requests.delete(f'https://68c941b9ceef5a150f641654.mockapi.io/Restaurante/{pedido}')

import requests 

prato = input('digite o que voce quer')
pedido={
    'prato':prato,
    'bebida':'caldo de cana',
    'mesa':'6'
}

requests.post("https://68c941b9ceef5a150f641654.mockapi.io/Restaurante/7",pedido )

import requests 

resposta = requests.get('https://68c941b9ceef5a150f641654.mockapi.io/Restaurante')

print(resposta.json())

import requests 
pedido={
    'Prato': 'arroz com feijao',
    'Bebida':'suco',
    'Mesa': '4'
}

requests.put('https://68c941b9ceef5a150f641654.mockapi.io/Restaurante/2',pedido)