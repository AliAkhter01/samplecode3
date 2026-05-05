import numpy as np
import pandas as pd
import matplotlib.pyplot as mtp
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

df = pd.read_csv('Customer_stat.csv')
x=df.iloc[:,[3,4]].values

wcss_list=[]
for i in range(1,11):
    kmeans=KMeans(n_clusters=i,init='k-means++',random_state=42)
    kmeans.fit(x)
    wcss_list.append(kmeans.inertia_)

mtp.plot(range(1,11),wcss_list)
mtp.title('Elbow methos cluster graph')
mtp.xlabel('no of clusters')
mtp.ylabel('wcss score')
mtp.show()

scale=StandardScaler()
x_scaled=scale.fit_transform(x)

kmeans=KMeans(n_clusters=5,init='k-means++',random_state=42)
y_predict=kmeans.fit_predict(x_scaled)

mtp.scatter(x[y_predict==0,0],x[y_predict==0,1],s=100,c='blue',label='Cluster 1')
mtp.scatter(x[y_predict==1,0],x[y_predict==1,1],s=100,c='red',label='cluster 2')
mtp.scatter(x[y_predict==2,0],x[y_predict==2,1],s=100,c='yellow',label='cluster 3')
mtp.scatter(x[y_predict==3,0],x[y_predict==3,1],s=100,c='purple',label='cluster 4')
mtp.scatter(x[y_predict==4,0],x[y_predict==4,1],s=100,c='green',label='cluster 5')
mtp.scatter(kmeans.cluster_centers_[:,0],kmeans.cluster_centers_[:,1],c='Orange',label='Centroid')
mtp.title("Customers Clusters")
mtp.xlabel("Annual Income")
mtp.ylabel("Spending score ")
mtp.legend()
mtp.show()


