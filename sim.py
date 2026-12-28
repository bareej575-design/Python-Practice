import math
import random

def anneal(state, get_nbr, value, temp):
    current = state

    while temp > 0.01:
        nxt = get_nbr(current)
        delta = value(nxt) - value(current)
        prob = math.exp(delta / temp)

        if delta > 0 or random.random() < prob:
            current = nxt

        temp *= 0.95

    return current


# Function to maximize
def value(x):
    return -(x - 36) ** 2 + 1296


# Generate a random neighboring solution
def get_nbr(x):
    return x + random.uniform(-1, 1)


# Main program
initial_state = random.uniform(-10, 10)
temperature = 100

best_solution = anneal(
    initial_state,
    get_nbr,
    value,
    temperature
)

print("Initial State:", round(initial_state, 4))
print("Best Solution:", round(best_solution, 4))
print("Maximum Value:", round(value(best_solution), 4))