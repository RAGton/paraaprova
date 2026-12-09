import json
from pathlib import Path

ARQUIVO_AGENDA = Path("agenda.json")


def carregar_agenda(caminho: Path = ARQUIVO_AGENDA) -> list[dict]:
    if not caminho.exists():
        return []
    try:
        with caminho.open("r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            return dados if isinstance(dados, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def salvar_agenda(compromissos: list[dict], caminho: Path = ARQUIVO_AGENDA) -> None:
    with caminho.open("w", encoding="utf-8") as arquivo:
        json.dump(compromissos, arquivo, ensure_ascii=False, indent=2)


def adicionar_compromisso(compromissos: list[dict]) -> None:
    titulo = input("Título/Contato: ").strip()
    data = input("Data (ex: 10/12/2026): ").strip()
    hora = input("Hora (ex: 14:30): ").strip()
    descricao = input("Observação: ").strip()

    if not titulo:
        print("O título não pode ficar vazio.")
        return

    compromissos.append({
        "titulo": titulo,
        "data": data,
        "hora": hora,
        "descricao": descricao,
    })
    salvar_agenda(compromissos)
    print("Compromisso salvo no arquivo!")


def listar_compromissos(compromissos: list[dict]) -> None:
    if not compromissos:
        print("\nAgenda vazia.")
        return

    print("\n=== COMPROMISSOS ===")
    for idx, item in enumerate(compromissos, start=1):
        print(f"{idx}. [{item.get('data', '')} {item.get('hora', '')}] {item.get('titulo', '')} — {item.get('descricao', '')}")


def remover_compromisso(compromissos: list[dict]) -> None:
    listar_compromissos(compromissos)
    if not compromissos:
        return

    try:
        indice = int(input("Número do item para remover: ")) - 1
        if 0 <= indice < len(compromissos):
            removido = compromissos.pop(indice)
            salvar_agenda(compromissos)
            print(f"Removido: {removido.get('titulo', '')}")
        else:
            print("Índice inválido.")
    except ValueError:
        print("Digite um número válido.")


def menu_agenda() -> None:
    compromissos = carregar_agenda()

    while True:
        print("\n1 - Adicionar compromisso")
        print("2 - Listar compromissos")
        print("3 - Remover compromisso")
        print("4 - Sair")

        opcao = input("Escolha uma opção: ").strip()
        if opcao == "1":
            adicionar_compromisso(compromissos)
        elif opcao == "2":
            listar_compromissos(compromissos)
        elif opcao == "3":
            remover_compromisso(compromissos)
        elif opcao == "4":
            print("Saindo da agenda.")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    menu_agenda()