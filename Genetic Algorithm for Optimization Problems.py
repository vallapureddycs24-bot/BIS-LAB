import random

def fitness(x, y):
    return 1 / (1 + x*x + y*y)

pop = [[random.uniform(-10, 10), random.uniform(-10, 10)] for _ in range(20)]

for gen in range(100):
    pop.sort(key=lambda p: fitness(*p), reverse=True)
    new = pop[:2]

    while len(new) < 20:
        p1, p2 = random.choices(pop[:10], k=2)
        child = [(p1[0]+p2[0])/2, (p1[1]+p2[1])/2]

        if random.random() < 0.1:
            child[random.randint(0, 1)] += random.uniform(-1, 1)

        child = [max(-10, min(10, v)) for v in child]
        new.append(child)

    pop = new

best = max(pop, key=lambda p: fitness(*p))
print("Best solution:", best)
print("Minimum value:", best[0]**2 + best[1]**2)



#OUTPUT:

#Best solution: [-0.0006973563790942487, -6.78022962363762e-05]
#Minimum value: 4.909030708383669e-07
