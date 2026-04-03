import random
import collections

# Constantes do jogo
DIGITS = (1, 2, 3, 4, 5)
COLORS = ("azul", "amarelo", "roxo")

# --- FUNÇÕES DE VERIFICAÇÃO ---

# Novas funções baseadas no manual
def has_exactly_two_even_numbers(code):
    """Verifica se há exatamente dois números pares no código."""
    even_count = sum(1 for num in code if num % 2 == 0)
    return even_count == 2

def is_sum_even(code):
    """Verifica se a soma de todos os números do código é par."""
    return sum(code) % 2 == 0

def has_ascending_order(code):
    """Verifica se os números estão em ordem crescente."""
    return code[0] < code[1] < code[2]

def has_no_repeating_digits(code):
    """Verifica se todos os dígitos no código são únicos."""
    return len(set(code)) == 3

# --- LISTA DE TODOS OS CRITÉRIOS POSSÍVEIS ---

CRITERIA_LIST = [
    # Verificadores de paridade
    {'desc': 'O número azul é par', 'func': lambda c: c[0] % 2 == 0},
    {'desc': 'O número amarelo é par', 'func': lambda c: c[1] % 2 == 0},
    {'desc': 'O número roxo é par', 'func': lambda c: c[2] % 2 == 0},
    {'desc': 'O número azul é ímpar', 'func': lambda c: c[0] % 2 != 0},
    {'desc': 'O número amarelo é ímpar', 'func': lambda c: c[1] % 2 != 0},
    {'desc': 'O número roxo é ímpar', 'func': lambda c: c[2] % 2 != 0},
    
    # Verificadores de comparação entre números
    {'desc': 'Azul é menor que Amarelo', 'func': lambda c: c[0] < c[1]},
    {'desc': 'Amarelo é menor que Roxo', 'func': lambda c: c[1] < c[2]},
    {'desc': 'Azul é maior que Roxo', 'func': lambda c: c[0] > c[2]},

    # Verificadores de contagem ou propriedades especiais
    {'desc': 'Há exatamente um número 3', 'func': lambda c: c.count(3) == 1},
    {'desc': 'Há exatamente dois números iguais', 'func': lambda c: len(set(c)) == 2},

    # Verificadores de comparação com um valor fixo
    {'desc': 'O número amarelo é maior que 2', 'func': lambda c: c[1] > 2},
    {'desc': 'O número azul é menor que 4', 'func': lambda c: c[0] < 4},
    
    # --- NOVOS VERIFICADORES INCLUÍDOS ---
    {'desc': 'O código tem exatamente dois números pares', 'func': has_exactly_two_even_numbers},
    {'desc': 'A soma dos números do código é par', 'func': is_sum_even},
    {'desc': 'Os números estão em ordem crescente', 'func': has_ascending_order},
    {'desc': 'Não há números repetidos', 'func': has_no_repeating_digits}
]

# --- FUNÇÕES PRINCIPAIS DO JOGO ---

def generate_unique_problem():
    """
    Gera um código secreto e um conjunto de Verificadores que garantem
    uma solução única.
    """
    all_possible_codes = [
        (a, b, c) for a in DIGITS for b in DIGITS for c in DIGITS
    ]

    while True:
        # 1. Gerar critérios aleatórios (entre 4 e 6)
        num_verifiers = random.randint(4, 6)
        verifiers = random.sample(CRITERIA_LIST, num_verifiers)
        verifier_map = {chr(65 + i): v for i, v in enumerate(verifiers)}
        
        # 2. Encontrar todas as soluções que satisfazem todos os critérios
        solutions = [
            code for code in all_possible_codes
            if all(v['func'](code) for v in verifiers)
        ]

        # 3. Verificar a unicidade da solução
        if len(solutions) == 1:
            secret_code = solutions[0]
            return secret_code, verifier_map

def check_proposal(proposal, verifiers, verifier_id):
    """
    Verifica se uma proposta atende ao critério de um verificador específico.
    """
    verifier = verifiers.get(verifier_id)
    if not verifier:
        return None  # Máquina inválida
    
    return verifier['func'](proposal)

def validate_guess(guess, secret_code):
    """
    Verifica se o palpite final está correto.
    """
    return guess == secret_code