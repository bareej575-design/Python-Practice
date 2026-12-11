features = [[0,0,0],[1,5,0],[2,0,0],[3,8,9]]

useful = []

for row in features:

 nz = 0

 for v in row:

     if v == 0:

        nz += 1

     if nz >= 2:

      useful.append(row)
print(useful)