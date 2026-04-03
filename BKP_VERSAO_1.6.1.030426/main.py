from new_criteria import CRITERIA_LIST
from game_logic import generate_unique_problem
from colorama import init, Fore, Style

# DEBUG flag (mude para True para exibir código secreto)
# AI: https://claude.ai/chat/777cd80c-dd32-4db0-8631-1f9d350ac044
DEBUG = False
init(autoreset=True)

def run_game():
    print(Fore.CYAN + "\nBEM-VINDO AO TURING MACHINE SIMPLIFICADO! VERSAO: 1.6.0 - AACF armandociappina@gmail.com" + Style.RESET_ALL)
    print(Fore.CYAN + "\n📋 Abrir no NAVEGADOR!!! Copie e cole no CMD:\ncd \"C:\\Users\\Armando Ciappina\\Estudo\\TuringMachine\" && streamlit run app.py" + Style.RESET_ALL)
    print(Fore.CYAN + "\nOpen: Local URL: http://localhost:8501   Network URL: http://192.168.0.246:8501" + Style.RESET_ALL)    
    print("... ")

    # Escolha do modo de jogo
    print("ESCOLHA SEU MODO DE JOGO:")
    print("  (1) MODO LÓGICA (Encontre qualquer solução válida)")
    print("  (2) MODO DESAFIO (Encontre o código secreto)")
    modo_jogo = input("\nSUA ESCOLHA (1/2): ").strip()
    if modo_jogo not in ['1', '2']:
        print(f"{Fore.RED}Opção inválida. O 'MODO LÓGICA' será iniciado por padrão.{Style.RESET_ALL}")
        modo_jogo = '1'

    # Mensagem clara sobre os níveis
    print("\nESCOLHA SEU NÍVEL DE DESAFIO:")
    print("  (1) FÁCIL     → VOCÊ VERÁ TODAS AS MÁQUINAS (MÁXIMO DE MÁQUINAS)")
    print("  (2) MÉDIO     → ALGUMAS PISTAS SERÃO OCULTADAS")
    print("  (3) DIFÍCIL   → APENAS POUCAS PISTAS REVELADAS (GRANDE DESAFIO)")

    dificuldade = input("\nSUA ESCOLHA (1/2/3): ").strip()

    # Mapeamento invertido para facilitar a escolha (1 = fácil, 3 = difícil)
    dificuldade_map = {"3": "easy", "2": "medium", "1": "hard"}
    nivel_dificuldade = dificuldade_map.get(dificuldade, "medium")
    codigo_secreto, verifier_map = generate_unique_problem(nivel_dificuldade)
    criterios_rodada = list(verifier_map.values())
    
    if DEBUG:
      print("=========================================================================")
      print(f"{Fore.RED}DEBUG: O código secreto desta rodada é: {codigo_secreto}{Style.RESET_ALL}")
      print("=========================================================================")
    
    print("\nFOLHA DE ANOTAÇÕES:")
    print(f"{Fore.BLUE}▲{Style.RESET_ALL}:   [1] [2] [3] [4] [5]")
    print(f"{Fore.YELLOW}■{Style.RESET_ALL}:   [1] [2] [3] [4] [5]")
    print(f"{Fore.MAGENTA}●{Style.RESET_ALL}:   [1] [2] [3] [4] [5]\n")
    
    print("=== DICAS LÓGICAS REVELADAS ===")
    for i, c in enumerate(criterios_rodada, start=1):
        desc_formatada = c["desc"].upper().replace("O NÚMERO ", "O NÚMERO DO ")
        desc_formatada = desc_formatada.replace("AZUL", f"{Fore.BLUE}▲{Style.RESET_ALL}")
        desc_formatada = desc_formatada.replace("AMARELO", f"{Fore.YELLOW}■{Style.RESET_ALL}")
        desc_formatada = desc_formatada.replace("ROXO", f"{Fore.MAGENTA}●{Style.RESET_ALL}")
        print(f"- MÁQUINA {chr(64+i)}: {desc_formatada}")
    print("=" * 75)
    
    tentativas = 0

    while True:
        entrada = input("DIGITE SEU PALPITE COM 3 NÚMEROS OU (S) PARA SAIR: ").strip()
        print("=========================================================================\n")
        if entrada.lower() == "s":
            print(f"VOCÊ DESISTIU! O CÓDIGO ERA: {codigo_secreto}")
            break

        try:
            palpite = tuple(int(x) for x in entrada)
            if len(palpite) != 3:
                print("PALPITE INVÁLIDO! DIGITE EXATAMENTE TRÊS NÚMEROS (ex: 123).")
                continue
            if not all(1 <= num <= 5 for num in palpite):
                print("PALPITE INVÁLIDO! OS NÚMEROS DEVEM ESTAR ENTRE 1 E 5.")
                continue
        except ValueError:
            print("ENTRADA INVÁLIDA! USE APENAS DÍGITOS DE 1 A 5 (ex: 213).")
            continue

        tentativas += 1

        print("\n=== VERIFICAÇÃO AUTOMÁTICA ===")
        acertou_todas_as_maquinas = True
        for i, criterio in enumerate(criterios_rodada, start=1):
            resultado = criterio["func"](palpite)
            if not resultado:
                acertou_todas_as_maquinas = False
            desc_formatada = criterio["desc"].upper().replace("O NÚMERO ", "O NÚMERO DO ")
            desc_formatada = desc_formatada.replace("AZUL", f"{Fore.BLUE}▲{Style.RESET_ALL}")
            desc_formatada = desc_formatada.replace("AMARELO", f"{Fore.YELLOW}■{Style.RESET_ALL}")
            desc_formatada = desc_formatada.replace("ROXO", f"{Fore.MAGENTA}●{Style.RESET_ALL}")
            status_colorido = f"{Fore.GREEN}VERDADEIRO{Style.RESET_ALL}" if resultado else f"{Fore.RED}FALSO{Style.RESET_ALL}"
            print(f"MÁQUINA {i} ({desc_formatada}): {status_colorido}")
        print("=========================================================================\n")
        
        plural = "VERIFICAÇÃO" if tentativas == 1 else "VERIFICAÇÕES"

        if modo_jogo == '1':
            # MODO LÓGICA (anteriormente implementado)
            if acertou_todas_as_maquinas:
                print(f"PARABÉNS! VOCÊ ENCONTROU UMA SOLUÇÃO VÁLIDA EM {tentativas} {plural}! PALPITE INSERIDO: {entrada}")
                if palpite != codigo_secreto and DEBUG:
                    print(f"{Fore.RED}DEBUG: O código secreto original era: {codigo_secreto}{Style.RESET_ALL}")
                break
        elif modo_jogo == '2':
            # MODO DESAFIO (original)
            if palpite == codigo_secreto:
                print(f"PARABÉNS! VOCÊ DESCOBRIU O CÓDIGO EM {tentativas} {plural}! PALPITE INSERIDO: {entrada}")
                break
            elif acertou_todas_as_maquinas:
                 print("\nSeu palpite atende a todas as máquinas, mas ainda não é o código secreto.\nContinue a refinar seu raciocínio!")
                 print("=========================================================================\n")
                 continue
            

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