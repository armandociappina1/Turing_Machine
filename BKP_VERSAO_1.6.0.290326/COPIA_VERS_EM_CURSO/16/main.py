from new_criteria_corrected import CRITERIA_LIST
from game_logic import generate_unique_problem
from colorama import init, Fore, Style

init(autoreset=True)

def run_game():
    
    print(Fore.CYAN + "\nBEM-VINDO AO TURING MACHINE SIMPLIFICADO! VERSAO: 14.01 - AACF armandoaiappina@gmail.com" + Style.RESET_ALL)
    print("... ")   
	
    # Mensagem clara sobre os níveis
    print("Escolha seu nível de desafio:")
    print("  (3) FÁCIL     → Você verá quase todas as pistas (mais máquinas)")
    print("  (2) MÉDIO     → Algumas pistas serão ocultas")    
    print("  (1) DIFÍCIL   → Apenas poucas pistas reveladas (máximo desafio)")

    dificuldade = input("\nSua escolha (1/2/3): ").strip()
    #print("=========================================================================")   
	
    dificuldade_map = {"1": "easy", "2": "medium", "3": "hard"}
    nivel_dificuldade = dificuldade_map.get(dificuldade, "medium")
    codigo_secreto, verifier_map = generate_unique_problem(nivel_dificuldade)
    criterios_rodada = list(verifier_map.values())
    
    # 🔒 Remova ou comente esta linha na versão final:
    # print(f"DEBUG: O código secreto desta rodada é: {codigo_secreto}")
    print("=========================================================================")
    print(f"{Fore.RED}DEBUG: O código secreto desta rodada é: {codigo_secreto}{Style.RESET_ALL}:")
    print("=========================================================================")
    print("\nFOLHA DE ANOTAÇÕES:")
    print(f"{Fore.BLUE}▲{Style.RESET_ALL}:   [1] [2] [3] [4] [5]")
    print(f"{Fore.YELLOW}■{Style.RESET_ALL}:   [1] [2] [3] [4] [5]")
    print(f"{Fore.MAGENTA}●{Style.RESET_ALL}:   [1] [2] [3] [4] [5]\n")
    
    print("=== DICAS LÓGICAS REVELADAS ===")  # Nome mais claro
    for i, c in enumerate(criterios_rodada, start=1):
        desc_formatada = c["desc"].upper().replace("O NÚMERO ", "O NÚMERO DO ")
        desc_formatada = desc_formatada.replace("AZUL", f"{Fore.BLUE}▲{Style.RESET_ALL}")
        desc_formatada = desc_formatada.replace("AMARELO", f"{Fore.YELLOW}■{Style.RESET_ALL}")
        desc_formatada = desc_formatada.replace("ROXO", f"{Fore.MAGENTA}●{Style.RESET_ALL}")
        print(f"- MÁQUINA {chr(64+i)}: {desc_formatada}")
    print("=" * 75)
    
    while True:
        entrada = input("CONFORME AS DICAS, DIGITE SEU PALPITE OU (S) SAIR: ")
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

        print("\n=== VERIFICAÇÃO AUTOMÁTICA ===")
        for i, criterio in enumerate(criterios_rodada, start=1):
            resultado = criterio["func"](palpite)
            desc_formatada = criterio["desc"].upper().replace("O NÚMERO ", "O NÚMERO DO ")
            desc_formatada = desc_formatada.replace("AZUL", f"{Fore.BLUE}▲{Style.RESET_ALL}")
            desc_formatada = desc_formatada.replace("AMARELO", f"{Fore.YELLOW}■{Style.RESET_ALL}")
            desc_formatada = desc_formatada.replace("ROXO", f"{Fore.MAGENTA}●{Style.RESET_ALL}")
            status_colorido = f"{Fore.GREEN}VERDADEIRO{Style.RESET_ALL}" if resultado else f"{Fore.RED}FALSO{Style.RESET_ALL}"
            print(f"MÁQUINA {i} ({desc_formatada}): {status_colorido}")
        print("="*75)

        if palpite == codigo_secreto:
            #print("PARABÉNS! VOCÊ DESCOBRIU O CÓDIGO!")
            print(Fore.CYAN + "\nPARABÉNS! VOCÊ DESCOBRIU O CÓDIGO!" + Style.RESET_ALL)			
            break

# Loop principal do jogo
if __name__ == "__main__":
    while True:
        run_game()
        print()
        replay = input("Deseja jogar novamente? (S/N): ").strip().lower()
        if replay not in ('s', 'sim', 'y', 'yes'):
            print("Obrigado por jogar! Até a próxima! 🚀")
            break
        print("\n" + "="*75 + "\n")