
import random

DIGITS = [1, 2, 3, 4, 5]

CRITERIA_LIST = [
    {'desc': 'Há exatamente um número 3', 'func': lambda c: c.count(3) == 1},
    {'desc': 'O número amarelo é maior que 2', 'func': lambda c: c[1] > 2},
    {'desc': 'A soma dos números é par', 'func': lambda c: sum(c) % 2 == 0},
    {'desc': 'O azul é maior que o roxo', 'func': lambda c: c[0] > c[2]},
    {'desc': 'O número roxo é ímpar', 'func': lambda c: c[2] % 2 == 1},
    {'desc': 'Os números estão em ordem crescente', 'func': lambda c: c[0] < c[1] < c[2]},
    {'desc': 'Os números estão em ordem decrescente', 'func': lambda c: c[0] > c[1] > c[2]},
    {'desc': 'A soma dos dois primeiros é igual ao último', 'func': lambda c: c[0] + c[1] == c[2]},
    {'desc': 'Todos os números são diferentes', 'func': lambda c: len(set(c)) == 3},
    {'desc': 'O número azul é par', 'func': lambda c: c[0] % 2 == 0},
    {'desc': 'Há exatamente dois números ímpares', 'func': lambda c: sum(d % 2 for d in c) == 2},
    {'desc': 'A soma é maior que 9', 'func': lambda c: sum(c) > 9},
]

def set_seed(seed=None):
    random.seed(seed)

def all_codes():
    return [(a,b,c) for a in DIGITS for b in DIGITS for c in DIGITS]

PRECOMP = None

def _precompute():
    global PRECOMP
    codes = all_codes()
    truth = []
    for crit in CRITERIA_LIST:
        s = {code for code in codes if crit['func'](code)}
        truth.append((crit, s))
    PRECOMP = (codes, truth)

def generate_unique_problem(num_verifiers=6):
    if num_verifiers < 1:
        raise ValueError("num_verifiers deve ser >= 1")
    if PRECOMP is None:
        _precompute()

    codes, truth = PRECOMP
    secret = random.choice(codes)
    candidates = set(codes)
    chosen = []
    valid_crits = [(crit, s) for (crit, s) in truth if secret in s]
    random.shuffle(valid_crits)

    while len(candidates) > 1:
        crit, s = max(valid_crits, key=lambda cs: len(candidates & cs[1]))
        new_candidates = candidates & s
        if new_candidates == candidates:
            valid_crits.remove((crit, s))
            if not valid_crits:
                return generate_unique_problem(num_verifiers)
            continue
        candidates = new_candidates
        chosen.append(crit)
        valid_crits.remove((crit, s))
        if not valid_crits and len(candidates) > 1:
            return generate_unique_problem(num_verifiers)

    filler = [crit for (crit, s) in valid_crits if crit not in chosen]
    random.shuffle(filler)
    for crit in filler:
        if len(chosen) >= num_verifiers:
            break
        chosen.append(crit)

    chosen = chosen[:num_verifiers]
    verifier_map = {chr(65 + i): {'desc': c['desc'], 'func': c['func']} for i, c in enumerate(chosen)}
    return secret, verifier_map
