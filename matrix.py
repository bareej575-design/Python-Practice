yt=[1,0,1,0]; yp=[1,0,0,0]

# [[TN,FP],[FN,TP]]

m=[[0,0],[0,0]]

for i in range(len(yt)):
  a,p2 = yt[i],yp[i]
  if a==0 and p2==0: m[0][0]+=1
  elif a==0 and p2==1: m[0][1]+=1
  elif a==1 and p2==0: m[1][0]+=1
  elif a==1 and p2==1: m[1][1]+=1
print(m) # [[2,0],[1,1]]
  