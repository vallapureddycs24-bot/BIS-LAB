import random
import math

cities = [(0, 0), (2, 3), (5, 2), (6, 6), (1, 5)]
n = len(cities)

dist = [[math.dist(cities[i], cities[j]) for j in range(n)] for i in range(n)]
pher = [[1.0] * n for _ in range(n)]

alpha, beta, rho = 1, 2, 0.5
best, best_cost = None, float('inf')

for _ in range(100):
    for ant in range(10):
        path = [random.randrange(n)]
        while len(path) < n:
            i = path[-1]
            choices = [j for j in range(n) if j not in path]

            weights = [(pher[i][j]**alpha) *
                       ((1/dist[i][j])**beta) for j in choices]

            nxt = random.choices(choices, weights=weights)[0]
            path.append(nxt)

        cost = sum(dist[path[i]][path[(i+1) % n]] for i in range(n))

        if cost < best_cost:
            best_cost = cost
            best = path[:]

        for i in range(n):
            a, b = path[i], path[(i+1) % n]
            pher[a][b] += 1 / cost
            pher[b][a] += 1 / cost

    for i in range(n):
        for j in range(n):
            pher[i][j] *= (1-rho)

print("Best route:", best + [best[0]])
print("Shortest distance:", round(best_cost, 2))


#OUTPUT:

#Best route: [1, 4, 3, 2, 0, 1]
#Shortest distance: 20.45
