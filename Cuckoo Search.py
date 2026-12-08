import random
import math

def fitness(p):
    return p[0]**2 + p[1]**2

n = 20
nests = [[random.uniform(-10, 10) for _ in range(2)] for _ in range(n)]
pa = 0.25

for _ in range(100):
    i = random.randrange(n)
    step = random.gauss(0, 1) / (abs(random.gauss(0, 1))**(1/1.5) + 1e-9)

    new = [nests[i][j] + 0.01 * step * random.gauss(0, 1) for j in range(2)]
    new = [max(-10, min(10, v)) for v in new]

    k = random.randrange(n)
    if fitness(new) < fitness(nests[k]):
        nests[k] = new

    for i in range(n):
        if random.random() < pa:
            nests[i] = [random.uniform(-10, 10) for _ in range(2)]

best = min(nests, key=fitness)

print("Best solution:", best)
print("Minimum value:", fitness(best))


#OUTPUT:
#Best solution: [-0.08872069115631795, -0.4798891008583475]
#Minimum value: 0.23816491016188798
