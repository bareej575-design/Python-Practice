from sklearn.cluster \
   import KMeans

X=[[1,2],[1,4],[10,2],[10,4]]

km=KMeans(n_clusters=2,

   random_state=0)

km.fit(X)

labels = km.labels_
print(labels) 