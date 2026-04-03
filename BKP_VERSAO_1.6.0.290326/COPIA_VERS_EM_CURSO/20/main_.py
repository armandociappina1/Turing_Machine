from colorama import init, Fore, Style

# Inicializa suporte a cores no terminal
init(autoreset=True)

from game_logic import generate_unique_problem

# DEBUG flag (mude para True para exibir código secreto)
DEBUG = True

def main():
    print("Bem-vindo ao Turing Machine Simplificado!")
    dificuldade_map = {"1": "easy", "2": "medium", "3": "hard"}
    escolha = input("Escolha a dificuldade (1-easy 2-medium 3-hard): ")
    dificuldade = dificuldade_map.get(escolha, "medium")

    codigo_secreto, criterios_rodada, verifier_map = generate_unique_problem(dificuldade)

    print("\nFOLHA DE ANOTAÇÕES:")
    print("▲:   [1] [2] [3] [4] [5]")
    print("■:   [1] [2] [3] [4] [5]")
    print("●:   [1] [2] [3] [4] [5]\n")

    print("=== MÁQUINAS DISPONÍVEIS ===")
    for i, criterio in enumerate(criterios_rodada, start=1):
        letra = chr(64 + i)
        print(f"- Máquina {letra}: {criterio['desc']}")
    print("=" * 75)
    if DEBUG:
        print(f"{Fore.RED}DEBUG: O código secreto desta rodada é: {codigo_secreto}{Style.RESET_ALL}")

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

        print("\n=== VERIFICAÇÃO AUTOMÁTICA ===")
        for i, criterio in enumerate(criterios_rodada, start=1):
            letra = chr(64 + i)
            resultado = criterio['func'](palpite)
            status = f"{Fore.GREEN}VERDADEIRO{Style.RESET_ALL}" if resultado else f"{Fore.RED}FALSO{Style.RESET_ALL}"
            print(f"MÁQUINA {letra} ({criterio['desc']}): {status}")
        print("==============================\n")

        print("=== RESULTADOS DAS MÁQUINAS ===")
        for i, criterio in enumerate(criterios_rodada, start=1):
            letra = chr(64 + i)
            resultado = criterio['func'](palpite)
            print(f"Máquina {letra}: {'VERDADEIRO' if resultado else 'FALSO'}")

        if palpite == codigo_secreto:
            print("Parabéns! Você descobriu o código!")
            break

if __name__ == "__main__":
    main()
