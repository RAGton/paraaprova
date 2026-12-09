import random


def criar_entidade(nome: str, hp: int, ataque: int, defesa: int, pocoes: int = 0) -> dict:
    return {
        "nome": nome,
        "hp": hp,
        "hp_max": hp,
        "ataque": ataque,
        "defesa": defesa,
        "pocoes": pocoes,
    }


def calcular_dano(ataque: int, defesa: int) -> int:
    variacao = random.randint(-3, 4)
    dano_bruto = ataque + variacao - int(defesa * 0.4)
    return max(1, dano_bruto)


def turno_heroi(heroi: dict, boss: dict) -> None:
    print(f"\n--- Turno de {heroi['nome']} (HP: {heroi['hp']}/{heroi['hp_max']} | Poções: {heroi['pocoes']}) ---")
    print("1 - Atacar")
    print("2 - Tomar poção (+25 HP)")

    escolha = input("Escolha sua ação: ").strip()
    if escolha == "2":
        if heroi["pocoes"] > 0:
            cura = 25
            heroi["pocoes"] -= 1
            heroi["hp"] = min(heroi["hp_max"], heroi["hp"] + cura)
            print(f"{heroi['nome']} tomou uma poção e recuperou {cura} de HP!")
        else:
            print("Sem poções restantes! Você perdeu o turno tentando procurar na mochila.")
    else:
        dano = calcular_dano(heroi["ataque"], boss["defesa"])
        boss["hp"] = max(0, boss["hp"] - dano)
        print(f"{heroi['nome']} atacou {boss['nome']} e causou {dano} de dano! (HP do boss: {boss['hp']}/{boss['hp_max']})")


def turno_boss(boss: dict, heroi: dict) -> None:
    if boss["hp"] <= 0:
        return
    dano = calcular_dano(boss["ataque"], heroi["defesa"])
    heroi["hp"] = max(0, heroi["hp"] - dano)
    print(f"{boss['nome']} atacou {heroi['nome']} e causou {dano} de dano! (Seu HP: {heroi['hp']}/{heroi['hp_max']})")


def jogar_rpg() -> None:
    heroi = criar_entidade("Herói", hp=100, ataque=24, defesa=10, pocoes=3)
    boss = criar_entidade("Boss Ancestral", hp=180, ataque=22, defesa=18, pocoes=0)

    print("=== BATALHA INICIADA ===")
    while heroi["hp"] > 0 and boss["hp"] > 0:
        turno_heroi(heroi, boss)
        if boss["hp"] <= 0:
            break
        turno_boss(boss, heroi)

    if heroi["hp"] > 0:
        print(f"\nVitória! {heroi['nome']} derrotou {boss['nome']}!")
    else:
        print(f"\nDerrota! {boss['nome']} venceu a batalha.")


if __name__ == "__main__":
    jogar_rpg()