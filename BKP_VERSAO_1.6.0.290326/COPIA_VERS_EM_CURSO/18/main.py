from new_criteria_corrected import CRITERIA_LIST
from game_logic import generate_unique_problem
from colorama import init, Fore, Style

init(autoreset=True)

def run_game():
    
    print(Fore.CYAN + "\nBEM-VINDO AO TURING MACHINE SIMPLIFICADO! VERSAO: 16.0 - AACF armandoaiappina@gmail.com" + Style.RESET_ALL)
    print("... ")   
	
    # Mensagem clara sobre os níveis
    print("ESCOLHA SEU NÍVEL DE DESAFIO:")
    print("  (1) FÁCIL     → VOCE VERÁ TODAS AS MÁQUINAS (MÁXIMO DE MÁQUINAS)")
    print("  (2) MÉDIO     → ALGUMAS PISTAS SERÃO OCULTADAS")    
    print("  (3) DIFÍCIL   → APENAS POUCAS PISTAS REVELADAS (GRANDE DESAFIO)")

    dificuldade = input("\nSUA ESCOLHA (1/2/3): ").strip()
    #print("=========================================================================")   
	
    dificuldade_map = {"3": "easy", "2": "medium", "1": "hard"} # invertido para facilitar a escolha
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
    
    tentativas = 0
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

        tentativas += 1  # Conta esta tentativa

        print("\n=== VERIFICAÇÃO AUTOMÁTICA ===")
        for i, criterio in enumerate(criterios_rodada, start=1):
            resultado = criterio["func"](palpite)
            desc_formatada = criterio["desc"].upper().replace("O NÚMERO ", "O NÚMERO DO ")
            desc_formatada = desc_formatada.replace("AZUL", f"{Fore.BLUE}▲{Style.RESET_ALL}")
            desc_formatada = desc_formatada.replace("AMARELO", f"{Fore.YELLOW}■{Style.RESET_ALL}")
            desc_formatada = desc_formatada.replace("ROXO", f"{Fore.MAGENTA}●{Style.RESET_ALL}")
            status_colorido = f"{Fore.GREEN}VERDADEIRO{Style.RESET_ALL}" if resultado else f"{Fore.RED}FALSO{Style.RESET_ALL}"
            print(f"MÁQUINA {i} ({desc_formatada}): {status_colorido}")
        print("==============================================================")

        if palpite == codigo_secreto:
            plural = "VERIFICAÇÃO" if tentativas == 1 else "VERIFICAÇÕES"
            print(f"PARABÉNS! VOCÊ DESCOBRIU O CÓDIGO EM {tentativas} {plural}!")
            break
 
# Loop principal do jogo
if __name__ == "__main__":
    while True:
        run_game()
        print()
        replay = input("DESEJA JOGAR NOVAMENTE? (S/N): ").strip().lower()
        if replay not in ('s', 'sim', 'y', 'yes'):
            print("OBRIGADO POR JOGAR! ATÉ A PRÓXIMA! 🚀")
            break
        print("\n" + "="*75 + "\n")