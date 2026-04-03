
import random

DIGITS = [1, 2, 3, 4, 5]

CRITERIA_LIST = [
    {'id': 'A>B', 'desc': 'Azul é maior que Amarelo', 'func': lambda c: c[0] > c[1]},
    {'id': 'B>A', 'desc': 'Amarelo é maior que Azul', 'func': lambda c: c[1] > c[0]},
    {'id': 'A>C', 'desc': 'Azul é maior que Roxo', 'func': lambda c: c[0] > c[2]},
    {'id': 'C>A', 'desc': 'Roxo é maior que Azul', 'func': lambda c: c[2] > c[0]},
    {'id': 'B>C', 'desc': 'Amarelo é maior que Roxo', 'func': lambda c: c[1] > c[2]},
    {'id': 'C>B', 'desc': 'Roxo é maior que Amarelo', 'func': lambda c: c[2] > c[1]},
    {'id': 'EXACT3', 'desc': 'Há exatamente um número 3', 'func': lambda c: c.count(3) == 1},
    {'id': 'Y>2', 'desc': 'O número Amarelo é maior que 2', 'func': lambda c: c[1] > 2},
    {'id': 'SUMPAR', 'desc': 'A soma dos números é par', 'func': lambda c: sum(c) % 2 == 0},
    {'id': 'ROXOÍMPAR', 'desc': 'O número Roxo é ímpar', 'func': lambda c: c[2] % 2 == 1},
    {'id': 'CRESC', 'desc': 'Os números estão em ordem crescente', 'func': lambda c: c[0] < c[1] < c[2]},
    {'id': 'DECR', 'desc': 'Os números estão em ordem decrescente', 'func': lambda c: c[0] > c[1] > c[2]},
    {'id': 'SOMA2=3', 'desc': 'A soma dos dois primeiros é igual ao último', 'func': lambda c: c[0] + c[1] == c[2]},
    {'id': 'TODOSDIF', 'desc': 'Todos os números são diferentes', 'func': lambda c: len(set(c)) == 3},
    {'id': 'AZULPAR', 'desc': 'O número Azul é par', 'func': lambda c: c[0] % 2 == 0},
    {'id': '2ÍMPARES', 'desc': 'Há exatamente dois números ímpares', 'func': lambda c: sum(d % 2 for d in c) == 2},
    {'id': 'SOMA>9', 'desc': 'A soma é maior que 9', 'func': lambda c: sum(c) > 9},
]

REDUNDANT_PAIRS = {
    ('A>B', 'B>A'),
    ('A>C', 'C>A'),
    ('B>C', 'C>B'),
    ('CRESC', 'DECR'),
}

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

def are_redundant(id1, id2):
    return (id1, id2) in REDUNDANT_PAIRS or (id2, id1) in REDUNDANT_PAIRS

def generate_unique_problem(difficulty='medium'):
    level_map = {'easy': 4, 'medium': 6, 'hard': 8}
    num_verifiers = level_map.get(difficulty, 6)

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
                return generate_unique_problem(difficulty)
            continue
        if any(are_redundant(crit['id'], c['id']) for c in chosen):
            valid_crits.remove((crit, s))
            continue
        candidates = new_candidates
        chosen.append(crit)
        valid_crits.remove((crit, s))
        if not valid_crits and len(candidates) > 1:
            return generate_unique_problem(difficulty)

    filler = [crit for (crit, s) in valid_crits if crit not in chosen]
    random.shuffle(filler)
    for crit in filler:
        if len(chosen) >= num_verifiers:
            break
        if any(are_redundant(crit['id'], c['id']) for c in chosen):
            continue
        chosen.append(crit)

    chosen = chosen[:num_verifiers]
    verifier_map = {chr(65 + i): {'desc': c['desc'], 'func': c['func']} for i, c in enumerate(chosen)}
    return secret, verifier_map
