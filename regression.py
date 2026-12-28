 # Regression: house price

sizes = [1000,1500,2000,2500]

prices = [200000,300000,400000,500000]

new = 2250

est = 0

for size in sizes:

   if size == new:

     est = size * 200

   if est == 0:

     est = new * 200
print(est)