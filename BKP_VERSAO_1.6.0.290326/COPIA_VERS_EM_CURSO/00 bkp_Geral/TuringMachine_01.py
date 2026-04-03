import random

# Representação de um dígito (1-5) e sua cor/forma. VERSAO: 1.01
# Não usaremos cores/formas na lógica, apenas os números.
DIGITS = [1, 2, 3, 4, 5]

# --- Biblioteca de Critérios de Verificadores ---
# Cada critério é uma função que recebe uma proposta (tupla de 3 dígitos)
# e retorna True ou False.
def is_even(num):
    return num % 2 == 0

def is_odd(num):
    return num % 2 != 0

def has_exact_count(proposal, digit, count):
    return proposal.count(digit) == count

def is_less_than(num, val):
    return num < val

def is_greater_than(num, val):
    return num > val

def compare_digits(proposal, digit_1_idx, digit_2_idx, op):
    d1 = proposal[digit_1_idx]
    d2 = proposal[digit_2_idx]
    if op == 'less':
        return d1 < d2
    if op == 'greater':
        return d1 > d2
    if op == 'equal':
        return d1 == d2
    return False

# Uma lista de critérios possíveis para o gerador de problemas.
# Inclui a função, a descrição e os parâmetros necessários.
CRITERIA_LIST = [
    # (função, descrição, parâmetros)
    {'func': lambda p: is_even(p[0]), 'desc': 'O número azul é par'},
    {'func': lambda p: is_even(p[1]), 'desc': 'O número amarelo é par'},
    {'func': lambda p: is_even(p[2]), 'desc': 'O número roxo é par'},
    {'func': lambda p: is_odd(p[0]), 'desc': 'O número azul é ímpar'},
    {'func': lambda p: is_odd(p[1]), 'desc': 'O número amarelo é ímpar'},
    {'func': lambda p: is_odd(p[2]), 'desc': 'O número roxo é ímpar'},
    {'func': lambda p: is_less_than(p[0], 4), 'desc': 'O número azul é menor que 4'},
    {'func': lambda p: is_greater_than(p[1], 2), 'desc': 'O número amarelo é maior que 2'},
    {'func': lambda p: has_exact_count(p, 3, 1), 'desc': 'Há exatamente um número 3'},
    {'func': lambda p: compare_digits(p, 0, 1, 'less'), 'desc': 'Azul é menor que Amarelo'},
]

# --- Simulação da Máquina ---
def check_proposal(proposal, verifier_map, verifier_id):
    """
    Verifica se a proposta do jogador satisfaz o critério de um Verificador.
    Retorna True (✅) ou False (X).
    """
    if verifier_id not in verifier_map:
        return None  # Verificador inválido
    
    criterion = verifier_map[verifier_id]['func']
    
    # A máquina aplica o critério à proposta, não ao código secreto.
    return criterion(proposal)

def validate_guess(guess, secret_code):
    """
    Verifica se o palpite final do jogador corresponde ao código secreto.
    """
    return tuple(guess) == secret_code

# --- Gerador de Problemas Aprimorado (com solução única) ---

def find_solutions(verifiers):
    """
    Encontra todos os códigos que satisfazem os critérios dos Verificadores.
    """
    solutions = []
    
    # Gera todos os 125 códigos possíveis (de 111 a 555)
    for d1 in DIGITS:
        for d2 in DIGITS:
            for d3 in DIGITS:
                candidate = (d1, d2, d3)
                
                # Assume que o candidato é uma solução, a menos que falhe em um critério.
                is_solution = True
                for verifier in verifiers.values():
                    criterion = verifier['func']
                    if not criterion(candidate):
                        is_solution = False
                        break  # Falhou, pode parar de testar este candidato
                
                if is_solution:
                    solutions.append(candidate)
                    
    return solutions

def generate_unique_problem():
    """
    Gera um código secreto e um conjunto de Verificadores que garantem
    uma solução única.
    """
    while True:
        # 1. Gerar critérios aleatórios
        num_verifiers = random.randint(4, 6)
        verifiers = random.sample(CRITERIA_LIST, num_verifiers)
        verifier_map = {chr(65 + i): v for i, v in enumerate(verifiers)}
        
        # 2. Testar todos os 125 códigos candidatos para encontrar as soluções
        solutions = find_solutions(verifier_map)
        
        # 3. Verificar se há exatamente uma solução
        if len(solutions) == 1:
            # Encontrou um problema válido! A solução única encontrada será o código secreto.
            secret_code = solutions[0]
            # O problema é válido. Retorna o código e os verificadores.
            return secret_code, verifier_map

# --- Bloco de Teste Principal ---
if __name__ == "__main__":
    print("--- Gerando um novo problema com SOLUÇÃO ÚNICA... ---")
    secret_code, verifiers = generate_unique_problem()
    
    print(f"O código secreto (para fins de teste): {secret_code}")
    print("\nVerificadores Ativos:")
    for verifier_id, verifier in verifiers.items():
        print(f"- Máquina {verifier_id}: {verifier['desc']}")
        
    print("\n--- Verificando a unicidade da solução... ---")
    all_solutions = find_solutions(verifiers)
    print(f"Encontrados {len(all_solutions)} solução(ões) que satisfazem todos os critérios.")
    print(f"Solução(ões) encontradas: {all_solutions}")

    # Simulação de uma rodada de teste para verificar a lógica.
    print("\n--- Simulando uma rodada de teste ---")
    
    # Exemplo de uma proposta do jogador.
    test_proposal = (1, 3, 5)
    print(f"O jogador propõe: {test_proposal}")
    
    # O jogador faz 3 perguntas sobre sua proposta.
    test_verifiers_to_ask = random.sample(list(verifiers.keys()), 3)
    
    for verifier_id in test_verifiers_to_ask:
        result = check_proposal(test_proposal, verifiers, verifier_id)
        if result is True:
            print(f"  -> Perguntou à Máquina {verifier_id}: ✅")
        elif result is False:
            print(f"  -> Perguntou à Máquina {verifier_id}: X")
        else:
            print(f"  -> Verificador {verifier_id} não existe.")
            
    # Simulação do palpite final do jogador.
    print("\n--- Testando o palpite final ---")
    
    # Para o teste, vamos usar a mesma proposta para o palpite final.
    guess_correct = validate_guess(test_proposal, secret_code)
    
    if guess_correct:
        print(f"Parabéns! O palpite {test_proposal} está correto.")
    else:
        print(f"O palpite {test_proposal} está incorreto.")
        print(f"O código correto era: {secret_code}")