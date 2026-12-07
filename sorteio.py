from random import choice
from time import sleep

OPCOES_SORTEIO = list(range(1, 11))
sistema = True
placar = {"vitorias" : 0 , "derrotas" : 0 }

while sistema:
    numero_sorteado = choice(OPCOES_SORTEIO)

    try:
        numero_usuario = int(input("Escolha um número para ser sorteado de 1 a 10: "))
    except ValueError:
        print("Digite um valor válido.")
        continue

    if not 1 <= numero_usuario <= 10:
        print("Digite um número entre 1 e 10.")
        continue

    print(f"\nO número que você escolheu foi {numero_usuario}")
    print("E o número sorteado foi...")
    sleep(1)

    if numero_sorteado == numero_usuario:
        print(f"O número {numero_sorteado}! Parabéns, ganhaste!!!")
        placar["vitorias"] += 1
    else:
        print(f"O número {numero_sorteado}. Infelizmente perdeste!!!")
        placar["derrotas"] += 1

    print(f"Placar atual -> Vitórias: {placar['vitorias']} | Derrotas: {placar['derrotas']}")
    
    while True:
        
        recomecar = input("\nDeseja jogar novamente? (s/n): ").strip().lower()
        if recomecar == "s":
            print("Reiniciando o sorteio...\n")
            sleep(1)
            break
        elif recomecar == "n":
            sistema = False
            print("Obrigado por jogar! Até à próxima.")
            break
        else:
            print("digite apenas 's' ou 'n' ")