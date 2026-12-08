import random

def fitness(p):
    return p[0]**2 + p[1]**2

n = 20
pos = [[random.uniform(-10, 10) for _ in range(2)] for _ in range(n)]
vel = [[0, 0] for _ in range(n)]

pbest = [p[:] for p in pos]
gbest = min(pbest, key=fitness)

for _ in range(100):
    for i in range(n):
        for j in range(2):
            vel[i][j] = (0.5 * vel[i][j] +
                         1.5 * random.random() * (pbest[i][j] - pos[i][j]) +
                         1.5 * random.random() * (gbest[j] - pos[i][j]))

            pos[i][j] += vel[i][j]
            pos[i][j] = max(-10, min(10, pos[i][j]))

        if fitness(pos[i]) < fitness(pbest[i]):
            pbest[i] = pos[i][:]

    gbest = min(pbest, key=fitness)

print("Best solution:", gbest)
print("Minimum value:", fitness(gbest))


OUTPUT:

Best solution: [1.318557548962372e-11, 2.517772620536472e-12]
Minimum value: 1.8019857996128892e-22
