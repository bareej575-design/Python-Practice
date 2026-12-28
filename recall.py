yt=[1,0,1,1,0,1]

yp=[1,0,1,0,0,1]

correct=tp=fp=fn=0

for i in range(len(yt)):
     if yt[i]==yp[i]: correct+=1
     if yt[i]==1 and yp[i]==1: tp+=1
     elif yt[i]==0 and yp[i]==1: fp+=1
     elif yt[i]==1 and yp[i]==0: fn+=1

acc = correct/len(yt)

prec = tp/(tp+fp)

rec = tp/(tp+fn)
print("Accuracy:",acc)
print("Precision:",prec)
print("Recall:",rec)