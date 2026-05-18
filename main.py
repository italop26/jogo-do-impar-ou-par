import random
print('Jogo do par ou impar') #Começo do jogo
com = j = cont = 0


while True:
    es = str(input('Par ou impar? [I] ou [P] ')).upper().strip() # Escolha do jogador
    com = random.randint(1, 10) #Escolha de numero do computador
    j = int(input('Escolha um numero: ')) #Escolha de numero do jogador

    #Fazer que o computador escolher diferente da escolha da primeira pergunta para jogador
    if es == 'I':
        com == 'P'

    else:
        es == 'I'
        com == 'P'


    r = com + j # soma dos numeros escolhidos de cada
    print(f'{com} + {j} = {r}')
    if r % 2 == 0:
        r = 'P' # Condição se o resultado for PAR
        if es == 'I':
            print('Computador ganhou!')
            break
        else: # Condição se o resultado for IMPAR
            es == 'P'
            print('Você ganhou!')

    else: #
        r == 'I'
        if es == 'P':
            print('Computador ganhou!')
            break
        else:
            es == 'I'
            print('Você ganhou!')
    cont += 1
#fim do jogo
print(f'foram {cont} vitorias consecutivas') # Ver quantas vitorias seguidas você ganhou do computador
print('Fim do jogo')







