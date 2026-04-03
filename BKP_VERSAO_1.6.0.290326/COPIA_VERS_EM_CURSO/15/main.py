from new_criteria_corrected import CRITERIA_LIST
from game_logic import generate_unique_problem
from colorama import init, Fore, Style

init(autoreset=True)

def run_game():
    print("BEM-VINDO AO TURING MACHINE SIMPLIFICADO!")
    dificuldade = input("ESCOLHA A DIFICULDADE (1-EASY 2-MEDIUM 3-HARD): ")
    
    dificuldade_map = {"1": "easy", "2": "medium", "3": "hard"}
    nivel_dificuldade = dificuldade_map.get(dificuldade, "medium")
    
    codigo_secreto, verifier_map = generate_unique_problem(nivel_dificuldade)
    criterios_rodada = list(verifier_map.values())
    # Adicione esta linha no seu main.py, logo após a geração do problema
    # para verificar a consistência.
    # Remova-a quando a verificação for concluída.
    #print("=========================================================================")
    print(f"DEBUG: O código secreto desta rodada é: {codigo_secreto}")
    print("=========================================================================")
    print("\nFOLHA DE ANOTAÇÕES:")
    print(f"{Fore.BLUE}▲{Style.RESET_ALL}:   [1] [2] [3] [4] [5]")
    print(f"{Fore.YELLOW}■{Style.RESET_ALL}:   [1] [2] [3] [4] [5]")
    print(f"{Fore.MAGENTA}●{Style.RESET_ALL}:   [1] [2] [3] [4] [5]\n")

    # A lista de máquinas disponíveis é sempre exibida
    print("=== MÁQUINAS DISPONÍVEIS ===")
    for i, c in enumerate(criterios_rodada, start=1):
        # Substitui os nomes das cores pelos símbolos correspondentes
        desc_formatada = c["desc"].upper().replace("O NÚMERO ", "O NÚMERO DO ")
        desc_formatada = desc_formatada.replace("AZUL", f"{Fore.BLUE}▲{Style.RESET_ALL}")
        desc_formatada = desc_formatada.replace("AMARELO", f"{Fore.YELLOW}■{Style.RESET_ALL}")
        desc_formatada = desc_formatada.replace("ROXO", f"{Fore.MAGENTA}●{Style.RESET_ALL}")
        
        print(f"- MÁQUINA {chr(64+i)}: {desc_formatada}")
    print("=" * 75)
    
    while True:
        entrada = input("CONFORME QUESTIONAMENTO DAS MÁQUINAS, DIGITE SEU PALPITE OU (S) SAIR': ")
        if entrada.lower() == "s":
            print(f"VOCÊ DESISTIU! O CÓDIGO ERA: {codigo_secreto}")
            break

        try:
            palpite = tuple(int(x) for x in entrada.strip())
            if len(palpite) != 3:
                print("PALPITE INVÁLIDO! DIGITE TRÊS NÚMEROS.")
                continue
        except ValueError:
            print("ENTRADA INVÁLIDA! DIGITE TRÊS NÚMEROS.")
            continue

        # A verificação automática é exibida após cada palpite
        print("\n=== VERIFICAÇÃO AUTOMÁTICA ===")
        for i, criterio in enumerate(criterios_rodada, start=1):
            resultado = criterio["func"](palpite)
            
            # Formata a descrição para a verificação também
            desc_formatada = criterio["desc"].upper().replace("O NÚMERO ", "O NÚMERO DO ")
            desc_formatada = desc_formatada.replace("AZUL", f"{Fore.BLUE}▲{Style.RESET_ALL}")
            desc_formatada = desc_formatada.replace("AMARELO", f"{Fore.YELLOW}■{Style.RESET_ALL}")
            desc_formatada = desc_formatada.replace("ROXO", f"{Fore.MAGENTA}●{Style.RESET_ALL}")

            if resultado:
                status_colorido = f"{Fore.GREEN}VERDADEIRO{Style.RESET_ALL}"
            else:
                status_colorido = f"{Fore.RED}FALSO{Style.RESET_ALL}"

            print(f"MÁQUINA {i} ({desc_formatada}): {status_colorido}")
        print("==============================================================\n")
        
        if palpite == codigo_secreto:
            print("PARABÉNS! VOCÊ DESCOBRIU O CÓDIGO!")
            break
    # Adicione esta linha no seu main.py, logo após a geração do problema
    # para verificar a consistência.
    # Remova-a quando a verificação for concluída.
    # print(f"DEBUG: O código secreto desta rodada é: {codigo_secreto}")
if __name__ == "__main__":
    run_game()