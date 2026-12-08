import random

def fitness(p):
    return p[0]**2 + p[1]**2

n = 20
wolves = [[random.uniform(-10, 10) for _ in range(2)] for _ in range(n)]

for t in range(100):
    wolves.sort(key=fitness)

    alpha = wolves[0][:]
    beta = wolves[1][:]
    delta = wolves[2][:]

    a = 2 - 2*t/100

    for wolf in wolves[3:]:
        for j in range(2):
            positions = []

            for leader in [alpha, beta, delta]:
                r1, r2 = random.random(), random.random()
                A = 2*a*r1 - a
                C = 2*r2
                positions.append(leader[j] - A*abs(C*leader[j] - wolf[j]))

            wolf[j] = sum(positions) / 3
            wolf[j] = max(-10, min(10, wolf[j]))

best = min(wolves, key=fitness)

print("Best solution:", best)
print("Minimum value:", fitness(best))


#OUTPUT:
#Best solution: [6.024515375676964e-24, 6.2936604489732705e-24]
#Minimum value: 7.590494735873857e-47
