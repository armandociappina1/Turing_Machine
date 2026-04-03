import random
from new_criteria import CRITERIA_LIST

REDUNDANT_PAIRS = [
    ("A>B", "B>A"),
    ("A>C", "C>A"),
    ("B>C", "C>B")
]

def are_redundant(a, b):
    return any({a, b} == set(pair) for pair in REDUNDANT_PAIRS)

def generate_unique_problem(difficulty):
    codes = [(x, y, z) for x in range(1, 6) for y in range(1, 6) for z in range(1, 6)]
    secret = random.choice(codes)
    candidates = set(codes)

    num_verifiers = {"easy": 4, "medium": 6, "hard": 8}.get(difficulty, 6)
    valid_crits = [(c, set(filter(c['func'], codes))) for c in CRITERIA_LIST]
    random.shuffle(valid_crits)

    chosen = []
    attempts = 0
    max_attempts = 200
    while len(candidates) > 1 and attempts < max_attempts:
        attempts += 1
        options = []
        for (crit, s) in valid_crits:
            inter = candidates & s
            options.append((crit, s, len(inter)))

        reduz = [t for t in options if 0 < t[2] < len(candidates)]
        if reduz:
            crit, s, _ = min(reduz, key=lambda t: t[2])
        else:
            poss = [t for t in options if t[2] > 0]
            if not poss:
                break
            crit, s, _ = min(poss, key=lambda t: t[2])

        if any(are_redundant(crit['id'], c['id']) for c in chosen):
            valid_crits = [(c,s) for (c,s) in valid_crits if c != crit]
            continue

        new_candidates = candidates & s
        if new_candidates == candidates:
            valid_crits = [(c,s) for (c,s) in valid_crits if c != crit]
            continue

        candidates = new_candidates
        chosen.append(crit)
        valid_crits = [(c,s) for (c,s) in valid_crits if c != crit]

    filler = [crit for (crit, s) in valid_crits if crit not in chosen]
    random.shuffle(filler)
    for crit in filler:
        if len(chosen) >= num_verifiers:
            break
        if any(are_redundant(crit['id'], c['id']) for c in chosen):
            continue
        chosen.append(crit)

    verifier_map = {chr(65+i): crit for i, crit in enumerate(chosen)}
    return secret, chosen, verifier_map
