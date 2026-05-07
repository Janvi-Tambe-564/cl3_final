from deap import base, creator, tools, algorithms
import random

# Setup
creator.create("FitnessMax", base.Fitness, weights=(1.0,))
creator.create("Ind", list, fitness=creator.FitnessMax)

toolbox = base.Toolbox()
toolbox.register("bit", random.randint, 0, 1)
toolbox.register("Ind", tools.initRepeat, creator.Ind, toolbox.bit, 20)
toolbox.register("pop", tools.initRepeat, list, toolbox.Ind)

toolbox.register("evaluate", lambda x: (sum(x),))
toolbox.register("mate", tools.cxTwoPoint)
toolbox.register("mutate", tools.mutFlipBit, indpb=0.1)
toolbox.register("select", tools.selTournament, tournsize=3)

# Run
pop = toolbox.pop(50)
algorithms.eaSimple(pop, toolbox, 0.5, 0.2, 10, verbose=False)

best = tools.selBest(pop, 1)[0]
print("Best:", best)
print("Fitness:", sum(best))