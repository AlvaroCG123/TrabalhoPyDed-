import random

def inicializar_tabuleiro(linhas, colunas):
    # Cria uma matriz preenchida com água (~) [cite: 25]
    return [['~' for _ in range(colunas)] for _ in range(linhas)]

def posicionar_navios(tabuleiro, quantidade):
    navios = 0
    while navios < quantidade:
        l = random.randint(0, len(tabuleiro) - 1)
        c = random.randint(0, len(tabuleiro[0]) - 1)
        if tabuleiro[l][c] == '~':
            tabuleiro[l][c] = 'N'  # 'N' de Navio (escondido)
            navios += 1

def exibir_tabuleiro(tabuleiro, mostrar_navios=False):
    print("\n  " + " ".join(str(i) for i in range(len(tabuleiro[0]))))
    for i, linha in enumerate(tabuleiro):
        exibicao = []
        for f in linha:
            if f == 'N' and not mostrar_navios:
                exibicao.append('~')
            else:
                exibicao.append(f)
        print(f"{i} {' '.join(exibicao)}")

def salvar_ranking(nome, pontos):
    # Salva a pontuação em arquivo texto conforme solicitado 
    with open("ranking.txt", "a") as arquivo:
        arquivo.write(f"{nome}: {pontos} pontos\n")

def mostrar_ranking():
    print("\n--- RANKING DE JOGADORES ---")
    try:
        with open("ranking.txt", "r") as arquivo:
            print(arquivo.read())
    except FileNotFoundError:
        print("Ainda não há recordes.")

# --- Lógica Principal do Jogo ---
nome = input("Digite seu nome: ")
linhas, colunas = 5, 5
tabuleiro = inicializar_tabuleiro(linhas, colunas)
posicionar_navios(tabuleiro, 5)

municao = 10  # Regra: começa com 10 munições [cite: 94]
pontos = 0

print(f"\nBem-vindo, {nome}! Você tem {municao} tiros.")

while municao > 0:
    exibir_tabuleiro(tabuleiro)
    try:
        tiro_l = int(input("Linha do tiro: "))
        tiro_c = int(input("Coluna do tiro: "))
        
        if tabuleiro[tiro_l][tiro_c] == 'N':
            print("BUM! Você acertou um navio!")
            tabuleiro[tiro_l][tiro_c] = 'X' # Marca acerto
            pontos += 10
            municao += 2  # Regra: cada acerto vale +2 munições [cite: 96]
        elif tabuleiro[tiro_l][tiro_c] == '~':
            print("Água...")
            tabuleiro[tiro_l][tiro_c] = 'O' # Marca erro
            municao -= 1  # Regra: cada tiro perde 1 munição [cite: 95]
        else:
            print("Você já atirou aqui!")
    except (ValueError, IndexError):
        print("Coordenadas inválidas. Tente novamente.")

print(f"\nFim de jogo! Pontuação final: {pontos}")
salvar_ranking(nome, pontos)
mostrar_ranking()