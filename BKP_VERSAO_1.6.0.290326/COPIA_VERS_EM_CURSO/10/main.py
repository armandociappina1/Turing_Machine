import sys
import game_logic as game_logic
from colorama import init, Fore, Style
import re

init(autoreset=True)

DEBUG_MODE = '--debug' in sys.argv

def paint_labels(text):
    mapping = {
        'Azul': f'{Fore.BLUE}▲ Triângulo Azul{Style.RESET_ALL}',
        'Amarelo': f'{Fore.YELLOW}■ Quadrado Amarelo{Style.RESET_ALL}',
        'Roxo': f'{Fore.MAGENTA}● Círculo Roxo{Style.RESET_ALL}',
    }
    
    # Substitui as palavras exatas pelas versões com ícones e cores
    for pat, repl in mapping.items():
        text = text.replace(pat, repl)
    return text

def print_board(verifiers):
    print(Fore.CYAN + "\n=== MÁQUINAS DISPONÍVEIS ===" + Style.RESET_ALL)
    for verifier_id, verifier in verifiers.items():
        desc = paint_labels(verifier['desc'])
        print(f"- Máquina {verifier_id}: {desc}")

def run_game():
    print(Fore.GREEN + "Bem-vindo ao Turing Machine Simplificado!" + Style.RESET_ALL)
    # Altera a solicitação de dificuldade
    difficulty = input("Escolha a dificuldade (1-easy 2-medium 3-hard): ").strip().lower()
    
    level_map = {'1': 'easy', '2': 'medium', '3': 'hard'}
    difficulty = level_map.get(difficulty, 'medium')
    
    secret, verifiers = game_logic.generate_unique_problem(difficulty)

    print(f"\n{Fore.GREEN}FOLHA DE ANOTAÇÕES:{Style.RESET_ALL}")
    print(f"{Fore.BLUE}▲:{Style.RESET_ALL}   [1] [2] [3] [4] [5]")
    print(f"{Fore.YELLOW}■:{Style.RESET_ALL}   [1] [2] [3] [4] [5]")
    print(f"{Fore.MAGENTA}●:{Style.RESET_ALL}   [1] [2] [3] [4] [5]\n")
    
    print_board(verifiers)

    if DEBUG_MODE:
        print(Fore.RED + f"[DEBUG] Código secreto: {secret}" + Style.RESET_ALL)

    history = []
    print(Fore.CYAN + "\n=== === === === === === === === === === === === === === === === === ===" + Style.RESET_ALL)
    while True:
    
        # Altera a solicitação de palpite
		
        proposal_str = input("Conforme questionamento das máquinas, digite seu palpite ou '(s) sair': ").strip()
        if proposal_str.lower() in ['s', 'sair', 'desisto']:
            print(Fore.RED + f"Você desistiu! O código era: {secret}" + Style.RESET_ALL)
            break

        raw = proposal_str.strip().replace(',', ' ')
        parts = [p for p in raw.split() if p]
        if len(parts) == 1 and len(parts[0]) == 3:
            try:
                proposal = tuple(int(d) for d in parts[0])
            except ValueError:
                print(Fore.RED + "Entrada inválida. Digite apenas números." + Style.RESET_ALL)
                continue
        else:
            try:
                proposal = tuple(int(p) for p in parts)
            except ValueError:
                print(Fore.RED + "Entrada inválida. Digite apenas números." + Style.RESET_ALL)
                continue

        if len(proposal) != 3 or any(d not in game_logic.DIGITS for d in proposal):
            print(Fore.RED + "Entrada inválida. Digite 3 dígitos de 1 a 5." + Style.RESET_ALL)
            continue

        results = {}
        print("\n=== RESULTADOS DAS MÁQUINAS ===")
        for vid, verifier in verifiers.items():
            result = verifier['func'](proposal)
            results[vid] = result
            print(f"Máquina {vid}: {'VERDADEIRO' if result else 'FALSO'}")

        history.append((proposal, results))

        if proposal == secret:
            print(Fore.GREEN + "Parabéns! Você encontrou o código secreto!" + Style.RESET_ALL)
            break

    # Exibe histórico no final
    if history:
        print(Fore.CYAN + "\n=== HISTÓRICO DE PERGUNTAS ===" + Style.RESET_ALL)
        for idx, (prop, res) in enumerate(history, 1):
            res_str = ', '.join([f"{vid}:{'V' if r else 'F'}" for vid, r in res.items()])
            print(f"{idx}. Palpite {prop} → {res_str}")

if __name__ == '__main__':
    run_game()