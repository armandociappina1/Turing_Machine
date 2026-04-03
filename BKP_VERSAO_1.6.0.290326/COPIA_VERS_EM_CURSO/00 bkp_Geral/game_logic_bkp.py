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

# Novos critérios adicionados
def is_triangle_equal_to_circle(code):
    """Verifica se o número do Triângulo (Azul) é igual ao do Círculo (Roxo)."""
    return code[0] == code[2]

def is_triangle_odd(code):
    """Verifica se o número do Triângulo (Azul) é ímpar."""
    return code[0] % 2 != 0

def is_square_less_than_circle(code):
    """Verifica se o número do Quadrado (Amarelo) é menor que o do Círculo (Roxo)."""
    return code[1] < code[2]


# --- LISTA DE TODOS OS CRITÉRIOS POSSÍVEIS ---

CRITERIA_LIST = [
    # Verificadores de paridade
    {'desc': 'O número azul é par', 'func': lambda c: c[0] % 2 == 0},
    {'desc': 'O número amarelo é par', 'func': lambda c: c[1] % 2 == 0},
    {'desc': 'O número roxo é par', 'func': lambda c: c[2] % 2 == 0},
    {'desc': 'O número azul é ímpar', 'func': lambda c: c[0] % 2 != 0},
    {'desc': 'O número amarelo é ímpar', 'func': lambda c: c[1] % 2 != 0},
    {'desc': 'O número roxo é ímpar', 'func': lambda c: c[2] % 2 != 0},

    # Verificadores de ordem e comparação
    {'desc': 'Azul é menor que Amarelo', 'func': lambda c: c[0] < c[1]},
    {'desc': 'Amarelo é menor que Roxo', 'func': lambda c: c[1] < c[2]},
    {'desc': 'Azul é menor que Roxo', 'func': lambda c: c[0] < c[2]},
    {'desc': 'Azul é maior que Amarelo', 'func': lambda c: c[0] > c[1]},
    {'desc': 'Amarelo é maior que Roxo', 'func': lambda c: c[1] > c[2]},
    {'desc': 'Azul é maior que Roxo', 'func': lambda c: c[0] > c[2]},

    # Verificadores de valor específico
    {'desc': 'O número azul é menor que 4', 'func': lambda c: c[0] < 4},
    {'desc': 'O número amarelo é menor que 4', 'func': lambda c: c[1] < 4},
    {'desc': 'O número roxo é menor que 4', 'func': lambda c: c[2] < 4},
    {'desc': 'O número azul é maior que 2', 'func': lambda c: c[0] > 2},
    {'desc': 'O número amarelo é maior que 2', 'func': lambda c: c[1] > 2},
    {'desc': 'O número roxo é maior que 2', 'func': lambda c: c[2] > 2},
    {'desc': 'O número azul é igual a 3', 'func': lambda c: c[0] == 3},
    {'desc': 'O número amarelo é igual a 3', 'func': lambda c: c[1] == 3},
    {'desc': 'O número roxo é igual a 3', 'func': lambda c: c[2] == 3},

    # Verificadores de grupo
    {'desc': 'Há exatamente um número 3', 'func': lambda c: collections.Counter(c)[3] == 1},
    {'desc': 'O número 3 não está no código', 'func': lambda c: 3 not in c},

    # Novos critérios adicionados
    {'desc': 'O número do Triângulo é igual ao do Círculo', 'func': is_triangle_equal_to_circle},
    {'desc': 'O número do Triângulo é ímpar', 'func': is_triangle_odd},
    {'desc': 'O número do Quadrado é menor que o do Círculo', 'func': is_square_less_than_circle},

    # Funções de verificação existentes (reutilizadas)
    {'desc': 'A soma dos números do código é par', 'func': is_sum_even},
    {'desc': 'Os números estão em ordem crescente', 'func': has_ascending_order},
    {'desc': 'Não há números repetidos', 'func': has_no_repeating_digits},
    {'desc': 'O código tem exatamente dois números pares', 'func': has_exactly_two_even_numbers}
]

def generate_unique_problem(num_verifiers):
    """
    Gera um código secreto e um conjunto de Verificadores, garantindo
    uma solução única. Recebe o número de verificadores como parâmetro.
    """
    all_possible_codes = [
        (a, b, c) for a in DIGITS for b in DIGITS for c in DIGITS
    ]

    while True:
        # 1. Selecionar critérios aleatórios, usando o número escolhido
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
    if verifier:
        return verifier['func'](proposal)
    return None

def validate_guess(guess, secret_code):
    """
    Verifica se o palpite final é o código secreto.
    """
    return guess == secret_code