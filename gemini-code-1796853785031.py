def insertion_sort(lista: list[int]) -> list[int]:
    for i in range(1, len(lista)):
        chave = lista[i]
        j = i - 1

        while j >= 0 and lista[j] > chave:
            lista[j + 1] = lista[j]
            j -= 1

        lista[j + 1] = chave

    return lista


def ler_lista_usuario() -> list[int]:
    entrada = input("Digite números separados por espaço (ex: 42 7 19 3 88): ").strip()
    if not entrada:
        return [64, 25, 12, 22, 11]
    return [int(item) for item in entrada.split()]


def executar_ordenacao() -> None:
    numeros = ler_lista_usuario()
    print("Original :", numeros)
    ordenada = insertion_sort(numeros.copy())
    print("Ordenada :", ordenada)


if __name__ == "__main__":
    executar_ordenacao()