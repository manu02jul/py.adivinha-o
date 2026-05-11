import random
import os

# Isso descobre o caminho exato de onde o seu script .py está salvo
diretorio_atual = os.path.dirname(__file__)

# Isso junta o caminho da pasta com o nome do arquivo
caminho_arquivo = os.path.join(diretorio_atual, "animais.txt")

with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
    # Seu código aqui...

def jogar_forca():
    print("*********************************")
    print("***Bem vindo ao jogo da Forca!***")
    print("*********************************")

    # 2) Menu de Temas e Abertura de Arquivo
    print("(1) Animais (2) Frutas (3) Países")
    tema = input("Escolha o tema: ")
    
    arquivo_nome = "animais.txt"
    if tema == "2":
        arquivo_nome = "frutas.txt"
    elif tema == "3":
        arquivo_nome = "paises.txt"

    palavras = []
    with open(arquivo_nome, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            palavras.append(linha.strip().upper())

    palavra_secreta = random.choice(palavras)
    letras_acertadas = ["_" for letra in palavra_secreta]
    
    enforcou = False
    acertou = False
    erros = 0  # 3) Controle de erros

    print(f"Palavra: {' '.join(letras_acertadas)}")

    while not enforcou and not acertou:
        chute = input("Qual letra? ").strip().upper()

        if chute in palavra_secreta:
            index = 0
            for letra in palavra_secreta:
                if chute == letra:
                    letras_acertadas[index] = letra
                index += 1
        else:
            erros += 1
            print(f"Ops, você errou! Faltam {7 - erros} tentativas.")

        # Lógica de parada
        enforcou = erros == 7
        acertou = "_" not in letras_acertadas
        
        print(f"Palavra: {' '.join(letras_acertadas)}")

    if acertou:
        print("Você Ganhou!")
    else:
        print(f"Você Perdeu! A palavra era {palavra_secreta}")

def jogar_adivinhacao():
    print("*********************************")
    print("Bem vindo ao jogo de Adivinhação!")
    print("*********************************")
    
    numero_secreto = random.randint(1, 100)
    tentativas = 5

    for rodada in range(1, tentativas + 1):
        print(f"Tentativa {rodada} de {tentativas}")
        chute = int(input("Digite um número entre 1 e 100: "))

        if chute == numero_secreto:
            print("Você acertou!")
            break
        elif chute > numero_secreto:
            print("O número secreto é menor.")
        else:
            print("O número secreto é maior.")

# 4) Menu de Jogos com Laço Infinito
def menu_principal():
    while True:
        print("*********************************")
        print("*******ESCOLHA O SEU JOGO********")
        print("*********************************")

        print("(1) Forca (2) Adivinhação (0) Sair")
        
        jogo = input("Qual jogo? ")

        if jogo == "1":
            jogar_forca()
        elif jogo == "2":
            jogar_adivinhacao()
        elif jogo == "0":
            print("Saindo do programa... Até logo!")
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    menu_principal()