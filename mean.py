d = [10,20,-1,40,-1,50]

total=0; count=0

for v in d:

  if v != -1:

   total+=v; count+=1

mean = total/count

out = []

for v in d:

   if v==-1: out.append(mean)

   else: out.append(v)
print(out)   