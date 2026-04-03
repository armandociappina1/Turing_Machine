import game_logic
import os
from colorama import init, Fore, Style
import itertools

# Inicializa o Colorama para que as cores funcionem em todos os terminais
init(autoreset=True)

def clear_screen():
    """Limpa a tela do terminal."""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_dynamic_notes(notes):
    """Exibe a folha de anotações dinâmica."""
    colors = {
        "azul": Fore.BLUE,
        "amarelo": Fore.YELLOW,
        "roxo": Fore.MAGENTA
    }
    
    print(f"\n{Fore.GREEN}Folha de Anotações:{Style.RESET_ALL}")
    for color, possibilities in notes.items():
        line = ""
        for digit in game_logic.DIGITS:
            if digit in possibilities:
                line += f"[{colors[color]}{digit}{Style.RESET_ALL}] "
            else:
                line += f"[{Fore.RED}X{Style.RESET_ALL}] "
        print(f"{colors[color]}{color.capitalize()}:{Style.RESET_ALL} {line}")

def update_notes(notes, proposal, verifiers, verifier_id, result):
    """
    Atualiza a folha de anotações com base na resposta da máquina.
    A função simula um processo de dedução.
    """
    
    # Encontrar o critério do verificador
    criterion = verifiers[verifier_id]['func']
    
    # 1. Encontrar todos os códigos que ainda são possíveis
    current_possible_codes = []
    for a in notes['azul']:
        for b in notes['amarelo']:
            for c in notes['roxo']:
                current_possible_codes.append((a, b, c))

    # 2. Filtrar os códigos que são consistentes com a nova pista
    new_possible_codes = []
    for code in current_possible_codes:
        if criterion(code) == result:
            new_possible_codes.append(code)

    # 3. Reconstruir a folha de anotações com base no novo conjunto
    new_possibilities = {
        "azul": set(),
        "amarelo": set(),
        "roxo": set()
    }
    
    for code in new_possible_codes:
        new_possibilities["azul"].add(code[0])
        new_possibilities["amarelo"].add(code[1])
        new_possibilities["roxo"].add(code[2])

    notes["azul"] = sorted(list(new_possibilities["azul"]))
    notes["amarelo"] = sorted(list(new_possibilities["amarelo"]))
    notes["roxo"] = sorted(list(new_possibilities["roxo"]))
    
    return notes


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
    
    # Inicia a folha de anotações
    anotacoes = {
        "azul": list(game_logic.DIGITS),
        "amarelo": list(game_logic.DIGITS),
        "roxo": list(game_logic.DIGITS)
    }

    clear_screen()
    print("--- " + Fore.CYAN + "Configuração da Máquina" + Style.RESET_ALL + " ---")
    print("Verificadores Ativos:")
    for verifier_id, verifier in verifiers.items():
        print(f"- Máquina {Fore.YELLOW}{verifier_id}{Style.RESET_ALL}: {verifier['desc']}")
    
    print_dynamic_notes(anotacoes)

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
                
                # Atualiza a folha de anotações com base na nova pista
                anotacoes = update_notes(anotacoes, proposal, verifiers, verifier_id, result)
                print_dynamic_notes(anotacoes)
                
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