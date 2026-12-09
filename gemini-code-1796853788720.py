def criar_tabuleiro() -> list[list[str]]:
    return [[" " for _ in range(3)] for _ in range(3)]


def exibir_tabuleiro(tabuleiro: list[list[str]]) -> None:
    print()
    for i, linha in enumerate(tabuleiro):
        print(f" {linha[0]} | {linha[1]} | {linha[2]} ")
        if i < 2:
            print("---+---+---")
    print()


def verificar_vencedor(tabuleiro: list[list[str]], jogador: str) -> bool:
    for i in range(3):
        if all(tabuleiro[i][j] == jogador for j in range(3)):
            return True
        if all(tabuleiro[j][i] == jogador for j in range(3)):
            return True

    if all(tabuleiro[i][i] == jogador for i in range(3)):
        return True
    if all(tabuleiro[i][2 - i] == jogador for i in range(3)):
        return True

    return False


def tabuleiro_cheio(tabuleiro: list[list[str]]) -> bool:
    return all(celula != " " for linha in tabuleiro for celula in linha)


def obter_jogada(tabuleiro: list[list[str]], jogador: str) -> tuple[int, int]:
    while True:
        try:
            linha = int(input(f"Jogador {jogador} - linha (1 a 3): ")) - 1
            coluna = int(input(f"Jogador {jogador} - coluna (1 a 3): ")) - 1
            if 0 <= linha <= 2 and 0 <= coluna <= 2:
                if tabuleiro[linha][coluna] == " ":
                    return linha, coluna
                print("Essa posição já está ocupada.")
            else:
                print("Digite valores entre 1 e 3.")
        except ValueError:
            print("Entrada inválida. Digite números inteiros.")


def jogar_velha() -> None:
    tabuleiro = criar_tabuleiro()
    jogador_atual = "X"

    while True:
        exibir_tabuleiro(tabuleiro)
        linha, coluna = obter_jogada(tabuleiro, jogador_atual)
        tabuleiro[linha][coluna] = jogador_atual

        if verificar_vencedor(tabuleiro, jogador_atual):
            exibir_tabuleiro(tabuleiro)
            print(f"Jogador {jogador_atual} venceu!")
            break

        if tabuleiro_cheio(tabuleiro):
            exibir_tabuleiro(tabuleiro)
            print("Empate (velha)!")
            break

        jogador_atual = "O" if jogador_atual == "X" else "X"


if __name__ == "__main__":
    jogar_velha()