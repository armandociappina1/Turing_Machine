from new_criteria_corrected import CRITERIA_LIST
from game_logic import generate_unique_problem

def run_game():
    print("Bem-vindo ao Turing Machine Simplificado!")
    dificuldade = input("Escolha a dificuldade (1-easy 2-medium 3-hard): ")
    
    dificuldade_map = {'1': 'easy', '2': 'medium', '3': 'hard'}
    nivel_dificuldade = dificuldade_map.get(dificuldade, 'medium')
    
    codigo_secreto, verifier_map = generate_unique_problem(nivel_dificuldade)
    criterios_rodada = list(verifier_map.values())

    print("\nFOLHA DE ANOTAÇÕES:")
    print("▲:   [1] [2] [3] [4] [5]")
    print("■:   [1] [2] [3] [4] [5]")
    print("●:   [1] [2] [3] [4] [5]\n")

    # A lista de máquinas disponíveis é sempre exibida
    print("=== MÁQUINAS DISPONÍVEIS ===")
    for i, c in enumerate(criterios_rodada, start=1):
        # Substitui os nomes das cores pelos símbolos correspondentes
        desc_formatada = c['desc'].replace('número Azul', '▲')
        desc_formatada = desc_formatada.replace('número Amarelo', '■')
        desc_formatada = desc_formatada.replace('número Roxo', '●')
        
        print(f"- Máquina {chr(64+i)}: {desc_formatada}")
    print("=" * 75)
    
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

        # A verificação automática é exibida após cada palpite
        print("\n=== VERIFICAÇÃO AUTOMÁTICA ===")
        for i, criterio in enumerate(criterios_rodada, start=1):
            resultado = criterio['func'](palpite)
            
            # Formata a descrição para a verificação também
            desc_formatada = criterio['desc'].replace('número Azul', '▲')
            desc_formatada = desc_formatada.replace('número Amarelo', '■')
            desc_formatada = desc_formatada.replace('número Roxo', '●')

            print(f"Máquina {i} ({desc_formatada}): {'VERDADEIRO' if resultado else 'FALSO'}")
        print("==============================\n")
        
        if palpite == codigo_secreto:
            print("Parabéns! Você descobriu o código!")
            break

if __name__ == "__main__":
    run_game()