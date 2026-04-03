import game_logic
import os

def clear_screen():
    """Limpa a tela do terminal."""
    os.system('cls' if os.name == 'nt' else 'clear')

def run_game():
    """
    Função principal que executa uma única sessão do jogo.
    """
    clear_screen()
    print("Bem-vindo ao Turing Machine (Versão de Terminal)!")
    print("==================================================")
    print("O objetivo é descobrir o código secreto de 3 dígitos (1 a 5).")
    print("Você tem 3 perguntas por rodada para um Verificador.")
    input("\nPressione Enter para começar...")

    # Gerar um novo problema com solução única.
    secret_code, verifiers = game_logic.generate_unique_problem()
    
    # Exibir o tabuleiro (os Verificadores e seus critérios).
    clear_screen()
    print("--- Configuração da Máquina ---")
    print("Verificadores Ativos:")
    for verifier_id, verifier in verifiers.items():
        print(f"- Máquina {verifier_id}: {verifier['desc']}")
    
    # Simulação da "folha de anotações" do jogador.
    print("\nFolha de Anotações:")
    print("Azul:    [1] [2] [3] [4] [5]")
    print("Amarelo: [1] [2] [3] [4] [5]")
    print("Roxo:    [1] [2] [3] [4] [5]")

    # Loop principal do jogo.
    max_rounds = 10
    has_won = False
    has_surrendered = False
    
    for round_num in range(1, max_rounds + 1):
        print(f"\n--- Rodada {round_num} ---")
        proposals_this_round = 0
        
        # O jogador pode fazer até 3 perguntas por rodada.
        while proposals_this_round < 3:
            proposal_str = input(f"Sua proposta para a pergunta {proposals_this_round + 1}/3 (e.g., 215): ")
            try:
                proposal = tuple(int(d) for d in proposal_str)
                if len(proposal) != 3 or any(d not in game_logic.DIGITS for d in proposal):
                    print("Entrada inválida. Digite 3 dígitos de 1 a 5 (e.g., 215).")
                    continue
            except (ValueError, IndexError):
                print("Entrada inválida. Digite 3 dígitos numéricos (e.g., 215).")
                continue
            
            verifier_id = input("Qual Máquina você quer perguntar (e.g., A): ").upper()
            
            result = game_logic.check_proposal(proposal, verifiers, verifier_id)
            if result is None:
                print("Máquina inválida. Tente novamente.")
            else:
                response = "✅" if result else "X"
                print(f"Resposta da Máquina {verifier_id} para a proposta {proposal}: {response}")
                proposals_this_round += 1
        
        # No final de cada rodada, o jogador pode chutar o código.
        print("\nVocê completou 3 perguntas nesta rodada.")
        final_guess_str = input("Seu palpite final para o código (e.g., 423), 'n' para continuar ou 'q' para desistir: ")
        
        if final_guess_str.lower() == 'q':
            print("\nVocê desistiu.")
            print("O código secreto era:", secret_code)
            has_surrendered = True
            break
        elif final_guess_str.lower() != 'n':
            try:
                final_guess = tuple(int(d) for d in final_guess_str)
                if game_logic.validate_guess(final_guess, secret_code):
                    print("\n🎉🎉 Parabéns! Você desvendou o código secreto! 🎉🎉")
                    print(f"O código era realmente: {secret_code}")
                    has_won = True
                    break  # Sai do loop da rodada
                else:
                    print("\n😔 Palpite incorreto. Tente novamente.")
            except (ValueError, IndexError):
                print("Entrada inválida. O jogo continua...")
    
    if not has_won and not has_surrendered:
        print("\nO tempo acabou! O código secreto era:", secret_code)

def main():
    """
    Loop principal que permite múltiplas sessões do jogo.
    """
    while True:
        run_game()
        play_again = input("\nQuer jogar novamente? (s/n): ")
        if play_again.lower() != 's':
            print("Obrigado por jogar!")
            break

if __name__ == "__main__":
    main()