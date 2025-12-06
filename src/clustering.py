from sklearn.preprocessing import StandardScaler 
from sklearn.cluster import KMeans 

def cluster_customs(df_rfm, n_clusters=4) : 
    scaler = StandardScaler()
    rfm_scaled = scaler.fit_transform(df_rfm)
    kmeans = KMeans(n_clusters = n_clusters, random_state = 42) 
    clusters =  kmeans.fit_predict(rfm_scaled)

    df_rfm["Cluster"] = clusters
    return df_rfm, kmeans