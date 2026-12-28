data = [10,20,30,40,50]

min_val=10; max_val=50

scaled = []

for x in data:

     sv = (x-min_val)/ \
        (max_val-min_val)

     scaled.append(sv)
print('scaled:', scaled)