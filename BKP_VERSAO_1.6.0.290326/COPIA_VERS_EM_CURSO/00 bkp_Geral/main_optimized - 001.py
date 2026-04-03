
import game_logic
from colorama import init, Fore, Style
import re

init(autoreset=True)

def paint_labels(text):
    mapping = {
        r'\\bAzul\\b': f'{Fore.BLUE}Triângulo{Style.RESET_ALL}',
        r'\\bAmarelo\\b': f'{Fore.YELLOW}Quadrado{Style.RESET_ALL}',
        r'\\bRoxo\\b': f'{Fore.MAGENTA}Círculo{Style.RESET_ALL}',
        r'\\bTriângulo\\b': f'{Fore.BLUE}Triângulo{Style.RESET_ALL}',
        r'\\bQuadrado\\b': f'{Fore.YELLOW}Quadrado{Style.RESET_ALL}',
        r'\\bCírculo\\b': f'{Fore.MAGENTA}Círculo{Style.RESET_ALL}',
    }
    for pat, repl in mapping.items():
        text = re.sub(pat, repl, text)
    return text

def print_board(verifiers):
    print(Fore.CYAN + "\n=== MÁQUINAS DISPONÍVEIS ===" + Style.RESET_ALL)
    for verifier_id, verifier in verifiers.items():
        desc = paint_labels(verifier['desc'])
        print(f"- Máquina {Fore.YELLOW}{verifier_id}{Style.RESET_ALL}: {desc}")

def run_game():
    secret, verifiers = game_logic.generate_unique_problem(6)
    print(Fore.GREEN + "Bem-vindo ao Turing Machine Simplificado!" + Style.RESET_ALL)
    print_board(verifiers)

    while True:
        proposal_str = input("\nDigite seu palpite (ex: 123 ou 1 2 3 ou 1,2,3) ou 'sair': ").strip()
        if proposal_str.lower() in ['sair', 'desisto']:
            print(Fore.RED + f"Você desistiu! O código era: {secret}" + Style.RESET_ALL)
            break

        raw = proposal_str.strip().replace(',', ' ')
        parts = [p for p in raw.split() if p]
        if len(parts) == 1 and len(parts[0]) == 3:
            proposal = tuple(int(d) for d in parts[0])
        else:
            try:
                proposal = tuple(int(p) for p in parts)
            except ValueError:
                print(Fore.RED + "Entrada inválida. Digite apenas números." + Style.RESET_ALL)
                continue

        if len(proposal) != 3 or any(d not in game_logic.DIGITS for d in proposal):
            print(Fore.RED + "Entrada inválida. Digite 3 dígitos de 1 a 5." + Style.RESET_ALL)
            continue

        print("\n=== RESULTADOS DAS MÁQUINAS ===")
        for vid, verifier in verifiers.items():
            result = verifier['func'](proposal)
            print(f"Máquina {vid}: {'VERDADEIRO' if result else 'FALSO'}")

        if proposal == secret:
            print(Fore.GREEN + "Parabéns! Você encontrou o código secreto!" + Style.RESET_ALL)
            break

if __name__ == '__main__':
    run_game()
