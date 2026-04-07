import random
print('=======================')
print( "Bem-vindo ao Tabuadex!")
print('=======================')

print('o objetivo é responder corretamente a uma série de problemas de tabuada para ganhar pontos.')
pontos = 0

while True:
    # declarando variaveis num1 e num2
    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)       
    # atribuindo valor calculado para a variavel resultado_correto do tipo int
    resultado_correto = num1 * num2

    # bloco try/except para tratamento de erro
    try:      
        # obter entrada do usuario ja convertendo texto para inteiro
        resposta_usuario = int(
            input(f"informe a multiplicacao de {num1} x {num2}:_"))
    except ValueError:                    
        # campo de entrada notificando usuario sobre erro na conversao de numero do tipo int
        continuar = input(
            "Erro: Valor incorreto, informe apenas números para multiplicação. Deseja continuar? (s/n):").strip()
        # estrutura de laço para tratar uma entrada de s/n
        while True:
            if len(continuar) == 0 or continuar not in "sn":
                continuar = input(
                    "Informe apenas (s/n). Deseja continuar?:").strip()
                continue
            break

        if continuar.lower() != 's':
            break
        continue
    
    # estrutura condicional para tratar resposta_usuario
    if resposta_usuario == resultado_correto:
        pontos += 10
        print(f'Correto! Você tem {pontos} ponto(s).')
    else:
        print(f'Errado! A resposta correta é {resultado_correto}. Você tem {pontos} ponto(s).')

    # captura entrada de usuario para s/n
    continuar = input('Deseja continuar? (s/n) ')
    if continuar.lower() != 's':
        print(f'Jogo encerrado. Você finalizou com {pontos} ponto(s).')
        break

