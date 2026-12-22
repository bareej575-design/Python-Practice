# Code Example 2: Confusion Matrix using Standard Python Lists

y_true = ["GOOD", "BAD", "BAD", "BAD"]
y_pred = ["BAD", "GOOD", "BAD", "GOOD"]

# [True Negative, False Positive]
# [False Negative, True Positive]
matrix = [[0, 0], [0, 0]]

for i in range(len(y_true)):
    actual = y_true[i]
    predicted = y_pred[i]

    if actual == "GOOD" and predicted == "GOOD":
        matrix[0][0] = matrix[0][0] + 1  # True Negative

    elif actual == "GOOD" and predicted == "BAD":
        matrix[0][1] = matrix[0][1] + 1  # False Positive

    elif actual == "BAD" and predicted == "GOOD":
        matrix[1][0] = matrix[1][0] + 1  # False Negative

    elif actual == "BAD" and predicted == "BAD":
        matrix[1][1] = matrix[1][1] + 1  # True Positive


# Get values from matrix
TN = matrix[0][0]
FP = matrix[0][1]
FN = matrix[1][0]
TP = matrix[1][1]


# Display Confusion Matrix
print("Confusion Matrix:")
for row in matrix:
    print(row)

print()

# Display explanation
print(f"TN = {TN}: {TN} GOOD person correctly identified as GOOD.")
print(f"FP = {FP}: {FP} GOOD person incorrectly flagged as BAD.")
print(f"FN = {FN}: {FN} BAD person incorrectly identified as GOOD.")
print(f"TP = {TP}: {TP} BAD person correctly identified as BAD.")