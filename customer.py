purchases = [2,15,1,20,5,12]

low = []; high = []

for pc in purchases:

    if pc > 8:

      high.append(pc)

    else:

      low.append(pc)
      
print('Low purchases:', low)
print('High purchases:', high)