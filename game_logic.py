# AI: https://claude.ai/chat/777cd80c-dd32-4db0-8631-1f9d350ac044
# AI: https://chat.qwen.ai/c/fd154875-d40b-4944-ae6d-c91e184392de
# DEBUG flag (mude para True para exibir código secreto)
# AI: https://claude.ai/chat/777cd80c-dd32-4db0-8631-1f9d350ac044
# VERSAO: 1.6.1 - AACF armandociappina@gmail.com
import random
from new_criteria import CRITERIA_LIST

DIGITS = [1, 2, 3, 4, 5]

REDUNDANT_PAIRS = {
    # Opostos diretos de comparação
    ('A>B', 'B>A'),
    ('A>C', 'C>A'),
    ('B>C', 'C>B'),

    # Ordem
    ('CRESC', 'DECR'),
    ('CRESC', 'ORDEM_MISTURADA'),
    ('DECR', 'ORDEM_MISTURADA'),

    # Primos
    ('PRIMO_NO_CODIGO', 'NENHUM_PRIMO'),

    # Igualdade entre dígitos
    ('TODOS_IGUAIS', 'TODOSDIF'),
    ('TODOS_IGUAIS', 'DOIS_IGUAIS'),
    ('TODOS_IGUAIS', 'PELO_MENOS_DOIS_IGUAIS'),
    ('TODOSDIF', 'DOIS_IGUAIS'),
    ('TODOSDIF', 'PELO_MENOS_DOIS_IGUAIS'),

    # Paridade
    ('TODOS_PARES', 'CONTAGEM_PAR'),

    # Soma / Roxo equivalente
    ('SOMA2=3', 'ROXO_SOMA_AZUL_AMARELO'),

    # Posição do maior/menor — contradições diretas
    ('AZUL_MAIOR', 'AZUL_MENOR'),
    ('AZUL_MAIOR', 'AZUL_MEIO'),
    ('AZUL_MENOR', 'AZUL_MEIO'),
    ('AMARELO_MENOR', 'A>B'),
    ('ROXO_MAIOR', 'A>C'),
    ('ROXO_MAIOR', 'B>C'),

    # Diferença max-min — mutuamente exclusivos entre si
    ('DIFERENCA_MAX_MIN_1', 'MAX-MIN=2'),
    ('DIFERENCA_MAX_MIN_1', 'MAX-MIN=3'),
    ('DIFERENCA_MAX_MIN_1', 'MAX-MIN=4'),
    ('MAX-MIN=2', 'MAX-MIN=3'),
    ('MAX-MIN=2', 'MAX-MIN=4'),
    ('MAX-MIN=3', 'MAX-MIN=4'),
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

def _pick_discriminating(valid_crits, candidates, top_n=5):
    """
    Em vez de sempre pegar o melhor critério (determinístico),
    seleciona aleatoriamente entre os top_n mais discriminantes.
    Isso garante variedade entre partidas sem perder qualidade.
    """
    useful = [
        (crit, s) for (crit, s) in valid_crits
        if len(candidates & s) < len(candidates)
    ]
    if not useful:
        return None
    useful.sort(key=lambda cs: len(candidates & cs[1]))
    top = useful[:top_n]
    return random.choice(top)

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

    max_attempts = 200
    attempts = 0

    while len(candidates) > 1:
        attempts += 1
        if attempts > max_attempts:
            return generate_unique_problem(difficulty)

        # Filtra redundantes com já escolhidos
        eligible = [
            (crit, s) for (crit, s) in valid_crits
            if not any(are_redundant(crit['id'], c['id']) for c in chosen)
        ]

        picked = _pick_discriminating(eligible, candidates, top_n=5)
        if picked is None:
            return generate_unique_problem(difficulty)

        crit, s = picked
        new_candidates = candidates & s
        if new_candidates == candidates:
            valid_crits.remove((crit, s))
            continue

        candidates = new_candidates
        chosen.append(crit)
        valid_crits.remove((crit, s))

    # Preenche até num_verifiers com critérios extras variados
    filler = [
        crit for (crit, s) in valid_crits
        if crit not in chosen
        and not any(are_redundant(crit['id'], c['id']) for c in chosen)
    ]
    random.shuffle(filler)
    for crit in filler:
        if len(chosen) >= num_verifiers:
            break
        chosen.append(crit)

    chosen = chosen[:num_verifiers]
    verifier_map = {chr(65 + i): {'desc': c['desc'], 'func': c['func']} for i, c in enumerate(chosen)}
    return secret, verifier_map
