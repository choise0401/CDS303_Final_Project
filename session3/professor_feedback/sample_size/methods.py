"""Shared, unchanged feature construction and fitting methods from Round2."""
import numpy as np
import pandas as pd
from sklearn.cluster import AgglomerativeClustering,KMeans,HDBSCAN,SpectralClustering
from sklearn.decomposition import PCA
from sklearn.preprocessing import RobustScaler,StandardScaler


CRIME=['crime_assault_w_dangerous_weapon_share','crime_burglary_share','crime_homicide_share',
       'crime_motor_vehicle_theft_share','crime_robbery_share','crime_sex_abuse_share',
       'crime_theft_f_auto_share','crime_theft_other_share']

LAND=['land_commercial_area_share','land_industrial_area_share','land_institutional_area_share',
      'land_mixed_area_share','land_other_area_share','land_recreational_area_share',
      'land_religious_area_share','land_residential_area_share','land_vacant_area_share']

ORIGINAL=CRIME+LAND

def features(data, feature_set):
    if feature_set=='original17':
        return data[ORIGINAL].copy(),CRIME,LAND
    crime=pd.DataFrame(index=data.index)
    crime['violent_share']=data[[CRIME[i] for i in [0,2,4,5]]].sum(axis=1)
    crime['vehicle_related_share']=data[[CRIME[3],CRIME[6]]].sum(axis=1)
    crime['other_theft_share']=data[CRIME[7]]
    crime['burglary_share']=data[CRIME[1]]
    land=data[[LAND[i] for i in [7,0,2,8,1]]].copy()
    if feature_set=='engineered10':
        # Diversity among the nine known, nonconflicting mapped categories.
        # This does not measure the unmapped or unresolved portions of a tract.
        p=data[LAND].to_numpy()/data[LAND].sum(axis=1).to_numpy()[:,None]
        logs=np.zeros_like(p);np.log(p,out=logs,where=p>0)
        land['land_diversity_index_0_100']=-(p*logs).sum(axis=1)/np.log(len(LAND))*100
    elif feature_set!='engineered9':
        raise ValueError(feature_set)
    return pd.concat([crime,land],axis=1),list(crime),list(land)

def representation(data, config):
    if config.get('legacy',False):
        z=StandardScaler().fit_transform(data[ORIGINAL])
        p=PCA(random_state=2000).fit(z)
        return p.transform(z)[:,:10],float(p.explained_variance_ratio_[:10].sum())
    table,crime,land=features(data,config['feature_set'])
    if config['scaler']=='standard':z=StandardScaler().fit_transform(table)
    elif config['scaler']=='robust':z=RobustScaler().fit_transform(table)
    elif config['scaler']=='percent_units':z=table.to_numpy().copy()
    else:raise ValueError(config['scaler'])
    alpha=float(config['crime_weight'])
    # Multiplying columns gives a weighted Euclidean representation compatible
    # with Ward; the two block lengths are accounted for explicitly.
    z[:,:len(crime)]*=np.sqrt(alpha/len(crime))
    z[:,len(crime):]*=np.sqrt((1-alpha)/len(land))
    if config['pca']=='variance80':
        p=PCA(n_components=.80,svd_solver='full',random_state=2000).fit(z)
        return p.transform(z),float(p.explained_variance_ratio_.sum())
    return z,1.0

def make_labels(matrix,config):
    algorithm=config['algorithm'];k=int(config.get('k',0))
    if algorithm=='ward':
        return AgglomerativeClustering(n_clusters=k,linkage='ward').fit_predict(matrix)
    if algorithm=='kmeans':
        return KMeans(n_clusters=k,n_init=20,random_state=2025).fit_predict(matrix)
    if algorithm in ['average_manhattan','complete_manhattan']:
        return AgglomerativeClustering(n_clusters=k,linkage=algorithm.split('_')[0],metric='manhattan').fit_predict(matrix)
    if algorithm=='spectral_nn':
        return SpectralClustering(n_clusters=k,affinity='nearest_neighbors',
            n_neighbors=int(config['n_neighbors']),assign_labels='kmeans',
            n_init=20,random_state=2025).fit_predict(matrix)
    if algorithm=='hdbscan':
        return HDBSCAN(min_cluster_size=int(config['min_cluster_size']),
            min_samples=int(config['min_samples']),metric='euclidean').fit_predict(matrix)
    raise ValueError(algorithm)
