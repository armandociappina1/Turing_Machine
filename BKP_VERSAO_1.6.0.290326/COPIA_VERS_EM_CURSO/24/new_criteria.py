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
    {'id': 'CRESC', 'desc': 'Os números estão em ordem crescente estrita', 'func': lambda c: c[0] < c[1] < c[2]},
    {'id': 'DECR', 'desc': 'Os números estão em ordem decrescente estrita', 'func': lambda c: c[0] > c[1] > c[2]},
    {'id': 'SOMA2=3', 'desc': 'A soma dos dois primeiros é igual ao último', 'func': lambda c: c[0] + c[1] == c[2]},
    {'id': 'TODOSDIF', 'desc': 'Todos os números são diferentes', 'func': lambda c: len(set(c)) == 3},
    {'id': 'AZULPAR', 'desc': 'O número Azul é par', 'func': lambda c: c[0] % 2 == 0},
    {'id': '2ÍMPARES', 'desc': 'Há exatamente dois números ímpares', 'func': lambda c: sum(d % 2 for d in c) == 2},
    {'id': 'SOMA>9', 'desc': 'A soma é maior que 9', 'func': lambda c: sum(c) > 9},
    {'id': 'MAX-MIN=2', 'desc': 'A diferença entre o maior e o menor número é 2', 'func': lambda c: max(c) - min(c) == 2},
    {'id': 'ORDEM_MISTURADA', 'desc': 'Os números não estão em ordem crescente (≤) nem decrescente (≥)',
     'func': lambda c: not (c[0] <= c[1] <= c[2]) and not (c[0] >= c[1] >= c[2])},
    {'id': 'AZUL_MEIO', 'desc': 'O número Azul está entre o Amarelo e o Roxo (em valor)',
     'func': lambda c: (c[1] < c[0] < c[2]) or (c[2] < c[0] < c[1])},
    {'id': 'PRIMO_NO_CODIGO', 'desc': 'Há pelo menos um número primo (2, 3 ou 5) no código',
     'func': lambda c: any(x in [2, 3, 5] for x in c)},
    {'id': 'NENHUM_PRIMO', 'desc': 'Nenhum número no código é primo',
     'func': lambda c: all(x not in [2, 3, 5] for x in c)},
    {'id': 'MULTIPLO_DE_3', 'desc': 'Um dos números é múltiplo de 3',
     'func': lambda c: any(x % 3 == 0 for x in c)},
    {'id': 'SOMA_PRIMEIROS_PAR', 'desc': 'A soma dos dois primeiros números é par',
     'func': lambda c: (c[0] + c[1]) % 2 == 0},
    {'id': 'PRODUTO_MAIOR_QUE_20', 'desc': 'O produto dos três números é maior que 20',
     'func': lambda c: c[0] * c[1] * c[2] > 20},
    {'id': 'DIFERENCA_MAX_MIN_1', 'desc': 'A diferença entre o maior e o menor número é 1',
     'func': lambda c: max(c) - min(c) == 1},
    {'id': 'EXISTE_SEQUENCIA', 'desc': 'Existe pelo menos um par de números consecutivos',
     'func': lambda c: any(abs(c[i] - c[j]) == 1 for i in range(3) for j in range(i + 1, 3))},
    {'id': 'DOIS_IGUAIS', 'desc': 'Há exatamente dois números iguais no código',
     'func': lambda c: len(set(c)) == 2},
    {'id': 'TODOS_IGUAIS', 'desc': 'Todos os números são iguais',
     'func': lambda c: len(set(c)) == 1},
    {'id': 'CONTAGEM_PAR', 'desc': 'A quantidade de números pares é par (0, 2, ...)',
     'func': lambda c: sum(1 for x in c if x % 2 == 0) % 2 == 0},
    {'id': 'SE_AZUL_PAR_ENTAO_ROXO_IMPAR', 'desc': 'Se o número Azul for par, então o número Roxo é ímpar',
     'func': lambda c: not (c[0] % 2 == 0) or (c[2] % 2 == 1)},
    {'id': 'AMBOS_OU_NENHUM_PAR', 'desc': 'Amarelo e Roxo são ambos pares ou ambos ímpares',
     'func': lambda c: (c[1] % 2 == c[2] % 2)},
    {'id': 'AZUL_MAIOR_E_SOMA_PAR', 'desc': 'Azul > Amarelo e a soma total dos três números é par',
     'func': lambda c: (c[0] > c[1]) and (sum(c) % 2 == 0)},

    # Novos critérios propostos
    {
        'id': 'AZUL_IGUAL_1',
        'desc': 'O número Azul é igual a 1',
        'func': lambda c: c[0] == 1
    },
    {
        'id': 'AMARELO_MENOR_3',
        'desc': 'O número Amarelo é menor que 3',
        'func': lambda c: c[1] < 3
    },
    {
        'id': 'ROXO_MAIOR_4',
        'desc': 'O número Roxo é maior que 4',
        'func': lambda c: c[2] > 4
    },
    {
        'id': 'SOMA_AZUL_ROXO_PAR',
        'desc': 'A soma de Azul e Roxo é par',
        'func': lambda c: (c[0] + c[2]) % 2 == 0
    },
    {
        'id': 'PRODUTO_AZUL_AMARELO_IMPAR',
        'desc': 'O produto de Azul e Amarelo é ímpar',
        'func': lambda c: (c[0] * c[1]) % 2 == 1
    },
    {
        'id': 'MEDIA_INTEIRA',
        'desc': 'A média dos três números é um número inteiro',
        'func': lambda c: sum(c) % 3 == 0
    },
    {
        'id': 'DOIS_PARES',
        'desc': 'Há exatamente dois números pares',
        'func': lambda c: sum(1 for x in c if x % 2 == 0) == 2
    },
    {
        'id': 'UM_IMPAR',
        'desc': 'Há exatamente um número ímpar',
        'func': lambda c: sum(1 for x in c if x % 2 == 1) == 1
    },
    {
        'id': 'NENHUM_1',
        'desc': 'Nenhum dos números é 1',
        'func': lambda c: all(x != 1 for x in c)
    },
    {
        'id': 'SE_AMARELO_PAR_ENTAO_AZUL_MAIOR_ROXO',
        'desc': 'Se Amarelo for par, então Azul é maior que Roxo',
        'func': lambda c: not (c[1] % 2 == 0) or (c[0] > c[2])
    },
    {
        'id': 'SOMA_DIFERENTE_DE_7',
        'desc': 'A soma dos três números não é 7',
        'func': lambda c: sum(c) != 7
    },
    {
        'id': 'SEQUENCIA_DE_3',
        'desc': 'Os três números formam uma sequência consecutiva (ex: 1,2,3 ou 3,2,1)',
        'func': lambda c: (c[0] + 1 == c[1] and c[1] + 1 == c[2]) or (c[0] - 1 == c[1] and c[1] - 1 == c[2])
    }
]

