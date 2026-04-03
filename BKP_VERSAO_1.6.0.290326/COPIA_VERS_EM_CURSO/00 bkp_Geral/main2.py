import game_logic
import os
from colorama import init, Fore, Style

# Inicializa o Colorama para que as cores funcionem em todos os terminais
init(autoreset=True)

def clear_screen():
    """Limpa a tela do terminal."""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_board(verifiers):
    """Exibe o tabuleiro do jogo com a nova folha de anotações."""
    print("--- " + Fore.CYAN + "Configuração da Máquina" + Style.RESET_ALL + " ---")
    print("Verificadores Ativos:")
    for verifier_id, verifier in verifiers.items():
        desc = verifier['desc']
        # Adiciona cor às palavras-chave na descrição
        desc = desc.replace('Azul', f'{Fore.BLUE}Triangulo{Style.RESET_ALL}').replace('Triangulo', f'{Fore.BLUE}Triangulo{Style.RESET_ALL}')
        desc = desc.replace('Amarelo', f'{Fore.YELLOW}Quadrado{Style.RESET_ALL}').replace('Quadrado', f'{Fore.YELLOW}Quadrado{Style.RESET_ALL}')
        desc = desc.replace('Roxo', f'{Fore.MAGENTA}Círculo{Style.RESET_ALL}').replace('Círculo', f'{Fore.MAGENTA}Círculo{Style.RESET_ALL}')
        print(f"- Máquina {Fore.YELLOW}{verifier_id}{Style.RESET_ALL}: {desc}")
    
    # Nova Folha de Anotações em ASCII
    print(f"\n{Fore.GREEN}Folha de Anotações:{Style.RESET_ALL}")
    
    board = f"""
  {Fore.BLUE}Triangulo{Style.RESET_ALL}  {Fore.YELLOW}Quadrado{Style.RESET_ALL}   {Fore.MAGENTA}Círculo{Style.RESET_ALL}    A  B  C  D  E  F  G  H   {Fore.BLUE}Triangulo{Style.RESET_ALL}  {Fore.YELLOW}Quadrado{Style.RESET_ALL}   {Fore.MAGENTA}Círculo{Style.RESET_ALL}
   (Azul)   (Amarelo)    (Roxo)                               (Azul)   (Amarelo)    (Roxo)
+----------+----------+----------+--+--+--+--+--+--+--+--+----------+----------+----------+
|          |          |          |  |  |  |  |  |  |  |  |    [5]   |    [5]   |    [5]   |
+----------+----------+----------+--+--+--+--+--+--+--+--+----------+----------+----------+
|          |          |          |  |  |  |  |  |  |  |  |    [4]   |    [4]   |    [4]   |
+----------+----------+----------+--+--+--+--+--+--+--+--+----------+----------+----------+
|          |          |          |  |  |  |  |  |  |  |  |    [3]   |    [3]   |    [3]   |
+----------+----------+----------+--+--+--+--+--+--+--+--+----------+----------+----------+
|          |          |          |  |  |  |  |  |  |  |  |    [2]   |    [2]   |    [2]   |
+----------+----------+----------+--+--+--+--+--+--+--+--+----------+----------+----------+
|          |          |          |  |  |  |  |  |  |  |  |    [1]   |    [1]   |    [1]   |
+----------+----------+----------+--+--+--+--+--+--+--+--+----------+----------+----------+
|          |          |          |  |  |  |  |  |  |  |  |          |          |          |
+----------+----------+----------+--+--+--+--+--+--+--+--+----------+----------+----------+
|          |          |          |  |  |  |  |  |  |  |  |          |          |          |
+----------+----------+----------+--+--+--+--+--+--+--+--+----------+----------+----------+
|          |          |          |  |  |  |  |  |  |  |  |          |          |          |
+----------+----------+----------+--+--+--+--+--+--+--+--+----------+----------+----------+
|          |          |          |  |  |  |  |  |  |  |  |          |          |          |
+----------+----------+----------+--+--+--+--+--+--+--+--+----------+----------+----------+
|          |          |          |  |  |  |  |  |  |  |  |          |          |          |
+----------+----------+----------+--+--+--+--+--+--+--+--+----------+----------+----------+
|          |          |          |  |  |  |  |  |  |  |  |          |          |          |
+----------+----------+----------+--+--+--+--+--+--+--+--+----------+----------+----------+
"""
    print(board)


def run_game():
    """Função principal que executa uma única sessão do jogo."""
    clear_screen()
    print("Bem-vindo ao " + Fore.GREEN + "Turing Machine" + Style.RESET_ALL + " (Versão de Terminal)!")
    print("==================================================")
    print("O objetivo é descobrir o código secreto de 3 dígitos (1 a 5).")
    print("Você tem 3 perguntas por rodada para um Verificador.")
    input("\nPressione Enter para começar...")

    while True:
        try:
            num_verifiers_input = input("Quantas máquinas serão usadas? (Mínimo 4 - Máximo 8): ")
            num_verifiers = int(num_verifiers_input)
            if 4 <= num_verifiers <= 8:
                break
            else:
                print(Fore.RED + "Por favor, digite um número entre 4 e 8." + Style.RESET_ALL)
        except ValueError:
            print(Fore.RED + "Entrada inválida. Por favor, digite um número." + Style.RESET_ALL)

    secret_code, verifiers = game_logic.generate_unique_problem(num_verifiers)
    
    clear_screen()
    print_board(verifiers)

    max_rounds = 10
    has_won = False
    has_surrendered = False
    
    for round_num in range(1, max_rounds + 1):
        print(f"\n--- {Fore.CYAN}Rodada {round_num}{Style.RESET_ALL} ---")
        proposals_this_round = 0
        
        while proposals_this_round < 3:
            proposal_str = input(f"Sua proposta para a pergunta {proposals_this_round + 1}/3: ")
            try:
                proposal = tuple(int(d) for d in proposal_str)
                if len(proposal) != 3 or any(d not in game_logic.DIGITS for d in proposal):
                    print(Fore.RED + "Entrada inválida. Digite 3 dígitos de 1 a 5." + Style.RESET_ALL)
                    continue
            except (ValueError, IndexError):
                print(Fore.RED + "Entrada inválida. Digite 3 dígitos numéricos." + Style.RESET_ALL)
                continue
            
            verifier_id = input("Qual Máquina você quer perguntar?: ").upper()
            
            result = game_logic.check_proposal(proposal, verifiers, verifier_id)
            if result is None:
                print(Fore.RED + "Máquina inválida. Tente novamente." + Style.RESET_ALL)
            else:
                response = Fore.GREEN + "✅" if result else Fore.RED + "X"
                print(f"Resposta da Máquina {Fore.YELLOW}{verifier_id}{Style.RESET_ALL} para a proposta {proposal}: {response}")
                proposals_this_round += 1
        
        print("\nVocê completou 3 perguntas nesta rodada.")
        final_guess_str = input("Seu palpite final para o código, 'n' para continuar ou 'q' para desistir: ")
        
        if final_guess_str.lower() == 'q':
            print(Fore.RED + "\nVocê desistiu." + Style.RESET_ALL)
            print("O código secreto era:", secret_code)
            has_surrendered = True
            break
        elif final_guess_str.lower() != 'n':
            try:
                final_guess = tuple(int(d) for d in final_guess_str)
                if game_logic.validate_guess(final_guess, secret_code):
                    print(Fore.GREEN + "\n🎉🎉 Parabéns! Você desvendou o código secreto! 🎉🎉" + Style.RESET_ALL)
                    print("O código era realmente:", secret_code)
                    has_won = True
                    break
                else:
                    print(Fore.RED + "\n😔 Palpite incorreto. Tente novamente." + Style.RESET_ALL)
            except (ValueError, IndexError):
                print(Fore.RED + "Entrada inválida. O jogo continua..." + Style.RESET_ALL)
    
    if not has_won and not has_surrendered:
        print(Fore.RED + "\nO tempo acabou! O código secreto era:" + Style.RESET_ALL, secret_code)

def main():
    """Loop principal que permite múltiplas sessões do jogo."""
    while True:
        run_game()
        play_again = input("\nQuer jogar novamente? (s/n): ")
        if play_again.lower() != 's':
            print("Obrigado por jogar!")
            break

if __name__ == "__main__":
    main()