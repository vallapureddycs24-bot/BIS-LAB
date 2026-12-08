import random

def express(gene):
    x = int(''.join(map(str, gene[:8])), 2)
    y = int(''.join(map(str, gene[8:])), 2)
    return x * 20/255 - 10, y * 20/255 - 10

def fitness(gene):
    x, y = express(gene)
    return 1 / (1 + x*x + y*y)

pop = [[random.randint(0, 1) for _ in range(16)] for _ in range(20)]

for _ in range(100):
    pop.sort(key=fitness, reverse=True)
    new = pop[:2]

    while len(new) < 20:
        p1, p2 = random.choices(pop[:10], k=2)

        point = random.randint(1, 15)
        child = p1[:point] + p2[point:]

        if random.random() < 0.1:
            i = random.randrange(16)
            child[i] = 1 - child[i]

        new.append(child)

    pop = new

best = max(pop, key=fitness)
x, y = express(best)

print("Best chromosome:", best)
print("Best x:", x)
print("Best y:", y)
print("Minimum value:", x*x + y*y)
print("Fitness:", fitness(best))


OUTPUT:
Best chromosome: [0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0]
Best x: -0.039215686274509665
Best y: 0.039215686274509665
Minimum value: 0.0030757400999615312
Fitness: 0.9969336910693751
