# Learn weight w so prediction w*x matches y=2*x

x, y = 3.0, 6.0
w = 0.0
learning_rate = 0.05
for epoch in range(20):
  prediction  = w * x
error = prediction - y
loss = error ** 2
gradient = 2 * error * x
w -= learning_rate * gradient
print(f"Epoch {epoch+1:02d}: w={w:.4f}, loss={loss:.5f}")
print("Final prediction:", round(w * x, 3))