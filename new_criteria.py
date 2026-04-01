CRITERIA_LIST = [
# 01
    {
        'id': 'A>B',
        'desc': 'Azul é maior que Amarelo',
        'func': lambda c: c[0] > c[1]
    },
# 02
    {
        'id': 'B>A',
        'desc': 'Amarelo é maior que Azul',
        'func': lambda c: c[1] > c[0]
    },
# 03
    {
        'id': 'A>C',
        'desc': 'Azul é maior que Roxo',
        'func': lambda c: c[0] > c[2]
    },
# 04
    {
        'id': 'C>A',
        'desc': 'Roxo é maior que Azul',
        'func': lambda c: c[2] > c[0]
    },
# 05
    {
        'id': 'B>C',
        'desc': 'Amarelo é maior que Roxo',
        'func': lambda c: c[1] > c[2]
    },
# 06
    {
        'id': 'C>B',
        'desc': 'Roxo é maior que Amarelo',
        'func': lambda c: c[2] > c[1]
    },
# 07
    {
        'id': 'EXACT3',
        'desc': 'Há exatamente um número 3',
        'func': lambda c: c.count(3) == 1
    },
# 08
    {
        'id': 'Y>2',
        'desc': 'O número Amarelo é maior que 2',
        'func': lambda c: c[1] > 2
    },
# 09
    {
        'id': 'SUMPAR',
        'desc': 'A soma dos números é par',
        'func': lambda c: sum(c) % 2 == 0
    },
# 10
    {
        'id': 'ROXOÍMPAR',
        'desc': 'O número Roxo é ímpar',
        'func': lambda c: c[2] % 2 == 1
    },
# 11
    {
        'id': 'CRESC',
        'desc': 'Os números estão em ordem crescente estrita',
        'func': lambda c: c[0] < c[1] < c[2]
    },
# 12
    {
        'id': 'DECR',
        'desc': 'Os números estão em ordem decrescente estrita',
        'func': lambda c: c[0] > c[1] > c[2]
    },
# 13
    {
        'id': 'SOMA2=3',
        'desc': 'A soma dos dois primeiros é igual ao último',
        'func': lambda c: c[0] + c[1] == c[2]
    },
# 14
    {
        'id': 'TODOSDIF',
        'desc': 'Todos os números são diferentes',
        'func': lambda c: len(set(c)) == 3
    },
# 15
    {
        'id': 'AZULPAR',
        'desc': 'O número Azul é par',
        'func': lambda c: c[0] % 2 == 0
    },
# 16
    {
        'id': '2ÍMPARES',
        'desc': 'Há exatamente dois números ímpares',
        'func': lambda c: sum(d % 2 for d in c) == 2
    },
# 17
    {
        'id': 'SOMA>9',
        'desc': 'A soma é maior que 9',
        'func': lambda c: sum(c) > 9
    },
# 18
    {
        'id': 'MAX-MIN=2',
        'desc': 'A diferença entre o maior e o menor número é 2',
        'func': lambda c: max(c) - min(c) == 2
    },
# 19
    {
        'id': 'ORDEM_MISTURADA',
        'desc': 'Os números não estão em ordem crescente (≤) nem decrescente (≥)',
        'func': lambda c: not (c[0] <= c[1] <= c[2]) and not (c[0] >= c[1] >= c[2])
    },
# 20
    {
        'id': 'AZUL_MEIO',
        'desc': 'O número Azul está entre o Amarelo e o Roxo (em valor)',
        'func': lambda c: (c[1] < c[0] < c[2]) or (c[2] < c[0] < c[1])
    },
# 21
    {
        'id': 'PRIMO_NO_CODIGO',
        'desc': 'Há pelo menos um número primo (2, 3 ou 5) no código',
        'func': lambda c: any(x in [2, 3, 5] for x in c)
    },
# 22
    {
        'id': 'NENHUM_PRIMO',
        'desc': 'Nenhum número no código é primo',
        'func': lambda c: all(x not in [2, 3, 5] for x in c)
    },
# 23
    {
        'id': 'MULTIPLO_DE_3',
        'desc': 'Um dos números é múltiplo de 3',
        'func': lambda c: any(x % 3 == 0 for x in c)
    },
# 24
    {
        'id': 'SOMA_PRIMEIROS_PAR',
        'desc': 'A soma dos dois primeiros números é par',
        'func': lambda c: (c[0] + c[1]) % 2 == 0
    },
# 25
    {
        'id': 'PRODUTO_MAIOR_QUE_20',
        'desc': 'O produto dos três números é maior que 20',
        'func': lambda c: c[0] * c[1] * c[2] > 20
    },
# 26
    {
        'id': 'DIFERENCA_MAX_MIN_1',
        'desc': 'A diferença entre o maior e o menor número é 1',
        'func': lambda c: max(c) - min(c) == 1
    },
# 27
    {
        'id': 'EXISTE_SEQUENCIA',
        'desc': 'Existe pelo menos um par de números consecutivos',
        'func': lambda c: any(abs(c[i] - c[j]) == 1 for i in range(3) for j in range(i + 1, 3))
    },
# 28
    {
        'id': 'DOIS_IGUAIS',
        'desc': 'Há exatamente dois números iguais no código',
        'func': lambda c: len(set(c)) == 2
    },
# 29
    {
        'id': 'TODOS_IGUAIS',
        'desc': 'Todos os números são iguais',
        'func': lambda c: len(set(c)) == 1
    },
# 30
    {
        'id': 'CONTAGEM_PAR',
        'desc': 'A quantidade de números pares é par (0, 2, ...)',
        'func': lambda c: sum(1 for x in c if x % 2 == 0) % 2 == 0
    },
# 31
    {
        'id': 'SE_AZUL_PAR_ENTAO_ROXO_IMPAR',
        'desc': 'Se o número Azul for par, então o número Roxo é ímpar',
        'func': lambda c: not (c[0] % 2 == 0) or (c[2] % 2 == 1)
    },
# 32
    {
        'id': 'AMBOS_OU_NENHUM_PAR',
        'desc': 'Amarelo e Roxo são ambos pares ou ambos ímpares',
        'func': lambda c: (c[1] % 2 == c[2] % 2)
    },
# 33
    {
        'id': 'AZUL_MAIOR_E_SOMA_PAR',
        'desc': 'Azul > Amarelo e a soma total dos três números é par',
        'func': lambda c: (c[0] > c[1]) and (sum(c) % 2 == 0)
    },
# 34
    {
        'id': 'SOMA_PRIMO',
        'desc': 'A soma dos três números é um número primo',
        'func': lambda c: sum(c) in [2, 3, 5, 7, 11, 13, 17]
    },
# 35
    {
        'id': 'TODOS_PARES',
        'desc': 'Todos os números são pares',
        'func': lambda c: all(x % 2 == 0 for x in c)
    },
# 36
    {
        'id': 'NENHUM_MULT_5',
        'desc': 'Nenhum número é múltiplo de 5',
        'func': lambda c: all(x % 5 != 0 for x in c)
    },
# 37
    {
        'id': 'AMARELO_DOBRO_AZUL',
        'desc': 'O número Amarelo é o dobro do número Azul',
        'func': lambda c: c[1] == 2 * c[0]
    },
# 38
    {
        'id': 'ROXO_SOMA_AZUL_AMARELO',
        'desc': 'O número Roxo é a soma de Azul e Amarelo',
        'func': lambda c: c[2] == c[0] + c[1]
    },
# 39
    {
        'id': 'PA_CRESCENTE',
        'desc': 'Azul, Amarelo e Roxo estão em progressão aritmética crescente',
        'func': lambda c: c[1] - c[0] == c[2] - c[1] and c[0] < c[1]
    },
# 40
    {
        'id': 'SE_AZUL_IMPAR_ENTAO_AMARELO_PAR',
        'desc': 'Se o número Azul for ímpar, então o número Amarelo é par',
        'func': lambda c: not (c[0] % 2 == 1) or (c[1] % 2 == 0)
    },
# 41
    {
        'id': 'PELO_MENOS_DOIS_IGUAIS',
        'desc': 'Há pelo menos dois números iguais',
        'func': lambda c: len(set(c)) < 3
    },
# 42
    {
        'id': 'SOMA_MULT_3',
        'desc': 'A soma dos números é um múltiplo de 3',
        'func': lambda c: sum(c) % 3 == 0
    },
# 43
    {
        'id': 'MAX-MIN=3',
        'desc': 'A diferença entre o maior e o menor número é 3',
        'func': lambda c: max(c) - min(c) == 3
    },
# 44
    {
        'id': 'MAX-MIN=4',
        'desc': 'A diferença entre o maior e o menor número é 4',
        'func': lambda c: max(c) - min(c) == 4
    },
# 45
    {
        'id': 'AZUL_MAIOR',
        'desc': 'Azul é o maior número do código',
        'func': lambda c: c[0] == max(c)
    },
# 46
    {
        'id': 'ROXO_MAIOR',
        'desc': 'Roxo é o maior número do código',
        'func': lambda c: c[2] == max(c)
    },
# 47
    {
        'id': 'AMARELO_MENOR',
        'desc': 'Amarelo é o menor número do código',
        'func': lambda c: c[1] == min(c)
    },
# 48
    {
        'id': 'AZUL_MENOR',
        'desc': 'Azul é o menor número do código',
        'func': lambda c: c[0] == min(c)
    },
# 49
    {
        'id': 'SOMA=9',
        'desc': 'A soma dos três números é igual a 9',
        'func': lambda c: sum(c) == 9
    },
# 50
    {
        'id': 'SOMA<7',
        'desc': 'A soma dos três números é menor que 7',
        'func': lambda c: sum(c) < 7
    },
# 51
    {
        'id': 'EXACT1',
        'desc': 'Há exatamente um número 1',
        'func': lambda c: c.count(1) == 1
    },
# 52
    {
        'id': 'EXACT5',
        'desc': 'Há exatamente um número 5',
        'func': lambda c: c.count(5) == 1
    },
# 53
    {
        'id': 'ROXO>3',
        'desc': 'O número Roxo é maior que 3',
        'func': lambda c: c[2] > 3
    },
# 54
    {
        'id': 'AMARELO_PAR',
        'desc': 'O número Amarelo é par',
        'func': lambda c: c[1] % 2 == 0
    }
]