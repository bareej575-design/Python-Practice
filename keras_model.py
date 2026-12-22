import numpy as np
import tensorflow as tf

tf.keras.utils.set_random_seed(42)
x = np.array([[0.0], [1.0], [2.0], [3.0]], dtype="float32")
y = np.array([[0.0], [2.0], [4.0], [6.0]], dtype="float32")
model = tf.keras.Sequential([
tf.keras.Input(shape=(1,)),
tf.keras.layers.Dense(1)
])
model.compile(optimizer=tf.keras.optimizers.SGD(learning_rate=0.05),
               loss="mse")
print("Before training:")
print(model.predict(x))         