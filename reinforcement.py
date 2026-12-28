# Reinforcement: rewards
position = 8
goal = 5; score = 3

actions = [1, 1, 1,1,1,1]

for action in actions:

    position += action

    if position == goal:

        reward = 10

    else:

        reward = -1
print("Position:", position)
print("Score:", score)