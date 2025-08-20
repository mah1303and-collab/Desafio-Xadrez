def criar_tabuleiro():
    # Peças pretas (maiúsculas) e brancas (minúsculas)
    tabuleiro = [
        ["T","C","B","D","R","B","C","T"],
        ["P","P","P","P","P","P","P","P"],
        ["--","--","--","--","--","--","--","--"],
        ["--","--","--","--","--","--","--","--"],
        ["--","--","--","--","--","--","--","--"],
        ["--","--","--","--","--","--","--","--"],
        ["p","p","p","p","p","p","p","p"],
        ["t","c","b","d","r","b","c","t"]
    ]
    return tabuleiro

def imprimir_tabuleiro(tabuleiro):
    print("   a  b  c  d  e  f  g  h")
    for i, linha in enumerate(tabuleiro, 1):
        print(f"{i} ", " ".join(linha))

def posicao_para_indices(pos):
    colunas = {"A":0,"B":1,"C":2,"D":3,"E":4,"F":5,"G":6,"H":7}
    coluna = colunas[pos[0].upper()]
    linha = int(pos[1]) - 1
    return linha, coluna

def mover(tabuleiro, origem, destino):
    ox, oy = posicao_para_indices(origem)
    dx, dy = posicao_para_indices(destino)
    
    peca = tabuleiro[ox][oy]
    if peca == "--":
        print("Nenhuma peça na origem!")
        return
    
    tabuleiro[dx][dy] = peca
    tabuleiro[ox][oy] = "--"

def jogar():
    tabuleiro = criar_tabuleiro()
    turno = "Brancas"
    
    while True:
        imprimir_tabuleiro(tabuleiro)
        print(f"\nVez das {turno}")
        
        jogada = input("Digite sua jogada (ex: E2 E4) ou 'sair': ")
        if jogada.lower() == "sair":
            break
        
        try:
            origem, destino = jogada.split()
            mover(tabuleiro, origem, destino)
            turno = "Pretas" if turno == "Brancas" else "Brancas"
        except:
            print("Jogada inválida! Use formato ex: E2 E4")

if __name__ == "__main__":
    jogar()
