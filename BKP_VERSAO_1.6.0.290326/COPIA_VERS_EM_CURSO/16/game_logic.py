import random
from new_criteria_corrected import CRITERIA_LIST

DIGITS = [1, 2, 3, 4, 5]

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