data=[10,20,30,40,50,60,70,80]

folds=2

fold_size=len(data)//folds

for i in range(folds):
  test=[]; train=[]
  start=i*fold_size
  end=start+fold_size
  for idx in range(len(data)):
    if start<=idx<end:
     test.append(data[idx])
    else:
     train.append(data[idx])
print("Fold",i+1)
print("Train:",train)      