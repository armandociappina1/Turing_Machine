from new_criteria import CRITERIA_LIST

def verificar_criterios(palpite, criterios):
    print("\n=== VERIFICAÇÃO AUTOMÁTICA ===")
    for i, criterio in enumerate(criterios, start=1):
        resultado = criterio['func'](palpite)
        print(f"Máquina {i} ({criterio['desc']}): {'VERDADEIRO' if resultado else 'FALSO'}")
    print("==============================\n")

def run_game():
    print("Bem-vindo ao Turing Machine Simplificado!")
    dificuldade = input("Escolha a dificuldade (1-easy 2-medium 3-hard): ")

    # Aqui você seleciona os critérios conforme a dificuldade
    # (substitua pela sua lógica real de seleção)
    criterios_rodada = CRITERIA_LIST[:8]  # exemplo: usa 8 primeiras máquinas

    print("\nFOLHA DE ANOTAÇÕES:")
    print("▲:   [1] [2] [3] [4] [5]")
    print("■:   [1] [2] [3] [4] [5]")
    print("●:   [1] [2] [3] [4] [5]\n")

    print("=== MÁQUINAS DISPONÍVEIS ===")
    for i, c in enumerate(criterios_rodada, start=1):
        print(f"- Máquina {chr(64+i)}: {c['desc']}")
    print("=" * 75)

    codigo_secreto = (5, 1, 3)  # Exemplo fixo; use sua geração aleatória

    while True:
        entrada = input("Conforme questionamento das máquinas, digite seu palpite ou '(s) sair': ")
        if entrada.lower() == 's':
            print(f"Você desistiu! O código era: {codigo_secreto}")
            break

        try:
            palpite = tuple(int(x) for x in entrada.strip())
            if len(palpite) != 3:
                print("Palpite inválido! Digite três números.")
                continue
        except ValueError:
            print("Entrada inválida! Digite três números.")
            continue

        # Verificação automática
        verificar_criterios(palpite, criterios_rodada)

        # Aqui continuaria sua lógica original de validação
        # e comparação palpite vs código real
        print("=== RESULTADOS DAS MÁQUINAS ===")
        for i, criterio in enumerate(criterios_rodada, start=1):
            resultado = criterio['func'](palpite)
            print(f"Máquina {chr(64+i)}: {'VERDADEIRO' if resultado else 'FALSO'}")

        if palpite == codigo_secreto:
            print("Parabéns! Você descobriu o código!")
            break

if __name__ == "__main__":
    run_game()
