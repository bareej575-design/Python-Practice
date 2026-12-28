import numpy as np

import tensorflow as tf

tf.keras.utils.set_random_seed(7)

x = np.array([[0,0],[0,1],[1,0],[1,1]], dtype="float32")

y = np.array([[0],[1],[1],[0]], dtype="float32")

model = tf.keras.Sequential([

tf.keras.Input(shape=(2,)),

tf.keras.layers.Dense(8, activation="tanh"),

tf.keras.layers.Dense(1, activation="sigmoid")

])

model.compile(optimizer=tf.keras.optimizers.Adam(0.05),

loss="binary_crossentropy", metrics=["accuracy"])

model.fit(x, y, epochs=500, verbose=0)

probabilities = model.predict(x, verbose=0).ravel()
predictions = (probabilities >= 0.5).astype(int)

print(f"{'Input (x1, x2)':<16}{'Target':>8}{'Predicted':>12}{'Probability':>14}")
print("-" * 50)
for inputs, target, prediction, probability in zip(x, y.ravel(), predictions, probabilities):
    print(
        f"({int(inputs[0])}, {int(inputs[1])})"
        f"{int(target):>16}{prediction:>12}{probability:>14.3f}"
    )
