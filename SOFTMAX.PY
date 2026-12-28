import math
scores = [2.0, 1.0, 0.1]
shift = max(scores)
exp_scores = [math.exp(x - shift) for x in scores]
total = sum(exp_scores)
probabilities = [x / total for x in exp_scores]
print("Class probabilities:", [round(x, 3) for x in probabilities])
print("Sum:", round(sum(probabilities), 6))
print("Predicted class:", probabilities.index(max(probabilities)))