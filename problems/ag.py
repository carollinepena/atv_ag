import random
import numpy as np
import matplotlib.pyplot as plt
from statistics import mean, stdev

ganhos = [92, 4, 43, 83, 84, 68, 92, 82, 6, 44, 32, 18, 56, 83, 25, 96, 70, 48, 14, 58]
pesos = [44, 46, 90, 72, 91, 40, 75, 35, 8, 54, 78, 40, 77, 15, 61, 17, 75, 29, 75, 63]
capacidade = 878
dim = 20

def avaliar(individuo):
    total_ganho = 0
    total_peso = 0
    for i in range(dim):
        if individuo[i] == 1:
            total_ganho += ganhos[i]
            total_peso += pesos[i]
    if total_peso > capacidade:
        return 0
    else:
        return total_ganho

def criar_populacao(tam):
    populacao = []
    for _ in range(tam):
        individuo = [random.randint(0, 1) for _ in range(dim)]
        populacao.append(individuo)
    return populacao

def selecao_torneio(populacao, fitness):
    selecionados = random.sample(list(zip(populacao, fitness)), 3)
    selecionados.sort(key=lambda x: x[1], reverse=True)
    return selecionados[0][0][:]

def crossover(pai1, pai2, tipo):

    if tipo == "um_ponto":
        ponto = random.randint(1, dim - 1)
        filho1 = pai1[:ponto] + pai2[ponto:]
        filho2 = pai2[:ponto] + pai1[ponto:]
    elif tipo == "dois_pontos":
        pontos = sorted(random.sample(range(1, dim), 2))  # Garante ordem
        p1 = random.randint(1, dim - 2)
        p2 = random.randint(p1 + 1, dim - 1)
        filho1 = pai1[:p1] + pai2[p1:p2] + pai1[p2:]
        filho2 = pai2[:p1] + pai1[p1:p2] + pai2[p2:]
    else:
        filho1, filho2 = [], []
        for i in range(dim):
            if random.random() < 0.5:
                filho1.append(pai1[i])
                filho2.append(pai2[i])
            else:
                filho1.append(pai2[i])
                filho2.append(pai1[i])
    return filho1, filho2

def mutacao(individuo):
    for i in range(len(individuo)):
        if random.random() < 0.02:
            individuo[i] = 1 - individuo[i]
    return individuo

def AG(tipo_crossover):
    tam_pop = 50
    geracoes = 500
    elitismo = 2
    taxa_crossover = 0.8
    pop = criar_populacao(tam_pop)

    melhor_por_geracao = []

    for g in range(geracoes):
        fitness = [avaliar(ind) for ind in pop]
        nova_pop = []

        melhores_idx = np.argsort(fitness)[-elitismo:]
        elite = [pop[i] for i in melhores_idx]

        melhor_por_geracao.append(max(fitness))

        #reproducao
        while len(nova_pop) < tam_pop - elitismo:
            pai1 = selecao_torneio(pop, fitness)
            pai2 = selecao_torneio(pop, fitness)

            #crossover
            if random.random() < taxa_crossover:
                filho1, filho2 = crossover(pai1, pai2, tipo_crossover)
            else:
                filho1, filho2 = pai1[:], pai2[:]

            #mutacao
            filho1 = mutacao(filho1)
            filho2 = mutacao(filho2)

            nova_pop.append(filho1)
            nova_pop.append(filho2)

        pop = nova_pop[:tam_pop - elitismo] + elite

    fitness = [avaliar(ind) for ind in pop]
    melhor = max(fitness)
    return melhor, melhor_por_geracao

tipos = ["um ponto", "dois pontos", "uniforme"]
resultados = {}
convergencias = {}

for tipo in tipos:
    print(f"Calculando... {tipo}")
    melhores = []
    todas_convergencias = []
    for _ in range(30):
        melhor, hist = AG(tipo)
        melhores.append(melhor)
        todas_convergencias.append(hist)
    resultados[tipo] = melhores
    convergencias[tipo] = np.mean(todas_convergencias, axis=0)

print("\n Resultados")
for tipo, valores in resultados.items():
    print(f"{tipo:12s} Média: {mean(valores):.2f}, Desvio: {stdev(valores):.2f}")

plt.figure(figsize=(10,6))
for tipo, valores in convergencias.items():
    plt.plot(valores, label=tipo)
plt.title("Gráfico de Convergência")
plt.xlabel("Geracao")
plt.ylabel("Fitness Medio")
plt.legend()
plt.show()

#dados da atividade 3
hill_trad = [1042, 965, 1013, 987, 947, 931, 904, 953, 927, 927, 1009, 1008, 864, 1018, 969, 898, 969, 1031, 915, 844, 1042, 967, 1008, 992, 965, 766, 1016, 989, 968, 967]
hill_est = [834, 890, 899, 857, 908, 901, 778, 777, 860, 781, 918, 916, 860, 865, 823, 762, 947, 883, 916, 844, 682, 968, 844, 875, 880, 762, 825, 955, 935, 929]

plt.figure(figsize=(9,6))
plt.boxplot([resultados["um ponto"], resultados["dois pontos"], resultados["uniforme"], hill_trad, hill_est])
plt.xticks([1, 2, 3, 4, 5],
           ["AG um ponto", "AG dois pontos", "AG Uniforme", "Hill Tradicional", "Hill Estocástico"])
plt.title("Comparação AG x Hill Climbing")
plt.ylabel("Fitness Final")
plt.show()
