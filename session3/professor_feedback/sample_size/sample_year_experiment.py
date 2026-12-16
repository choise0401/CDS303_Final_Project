"""Separate geographic N from incident counts; no duplicated tract samples."""
from __future__ import annotations
import hashlib,json,os,time,warnings
from pathlib import Path
os.environ.setdefault('LOKY_MAX_CPU_COUNT','1')
import matplotlib
if __name__=='__main__':
    matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.metrics import adjusted_rand_score,pairwise_distances,silhouette_samples
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits
import methods as m

ROOT=Path(__file__).resolve().parent
OFFENSES=['ARSON','ASSAULT W/DANGEROUS WEAPON','BURGLARY','HOMICIDE','MOTOR VEHICLE THEFT',
          'ROBBERY','SEX ABUSE','THEFT F/AUTO','THEFT/OTHER']
CRIME_COLUMNS=['crime_'+s.lower().replace('/','_').replace(' ','_')+'_share' for s in OFFENSES]
RECIPES={
 'original_ward9':{'legacy':True,'feature_set':'original17','scaler':'standard','crime_weight':8/17,'pca':'legacy10','algorithm':'ward','k':9},
 'original_kmeans3':{'legacy':True,'feature_set':'original17','scaler':'standard','crime_weight':8/17,'pca':'legacy10','algorithm':'kmeans','k':3},
 'engineered_kmeans5':{'legacy':False,'feature_set':'engineered10','scaler':'standard','crime_weight':.25,'pca':'variance80','algorithm':'kmeans','k':5},
}

def matrix_from_counts(snapshot,counts):
    table=snapshot.copy()
    totals=counts.sum(axis=1)
    assert (totals>0).all() and counts.index.equals(table.index)
    shares=counts.div(totals,axis=0)*100
    for offense,col in zip(OFFENSES,CRIME_COLUMNS):table[col]=shares[offense]
    table['crime_records']=totals
    np.testing.assert_allclose(table[CRIME_COLUMNS].sum(axis=1),100,atol=1e-10)
    return table

def measure(data,recipe,ref17_scaler,ref10_scaler):
    config=RECIPES[recipe]
    z,variance=m.representation(data,config)
    labels=m.make_labels(z,config)
    values=silhouette_samples(z,labels)
    ref17=ref17_scaler.transform(data[m.ORIGINAL])
    engineered,_,_=m.features(data,'engineered10')
    ref10=ref10_scaler.transform(engineered)
    scores17=silhouette_samples(ref17,labels);scores10=silhouette_samples(ref10,labels)
    sizes=pd.Series(labels).value_counts()
    return {'recipe':recipe,'n_tracts':len(data),'silhouette_native':float(values.mean()),
        'silhouette_reference17':float(scores17.mean()),'silhouette_reference10':float(scores10.mean()),
        'negative_native_pct':float(100*(values<0).mean()),'min_cluster_size':int(sizes.min()),
        'max_cluster_size':int(sizes.max()),'clusters_under5':int(sizes.lt(5).sum()),
        'dimensions':z.shape[1],'retained_variance':variance},pd.Series(labels,index=data.index)

def summary(detail,groups,columns):
    return detail.groupby(groups)[columns].agg(['mean','std','min','max']).reset_index()

def flatten(frame):
    frame=frame.copy()
    frame.columns=['_'.join(str(x) for x in col if str(x)) if isinstance(col,tuple) else col for col in frame.columns]
    return frame

def plots(curve,cohorts,thinning,output):
    colors={'original_ward9':'#336B87','original_kmeans3':'#A05C43','engineered_kmeans5':'#557F66'}
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
    fig,axes=plt.subplots(1,2,figsize=(12,4.5))
    for recipe,color in colors.items():
        a=curve[curve.recipe.eq(recipe)]
        for ax,col in zip(axes,['silhouette_native','silhouette_reference17']):
            means=a.groupby('sample_n')[col].mean();std=a.groupby('sample_n')[col].std().fillna(0)
            ax.plot(means.index,means.values,marker='o',color=color,label=recipe)
            ax.fill_between(means.index,means-std,means+std,color=color,alpha=.13)
    axes[0].set(title='Geographic sample size: refit at each N',ylabel='Fit-space silhouette',xlabel='Tracts sampled from the same 206')
    axes[1].set(title='Same experiment in fixed original-17 units',ylabel='Reference silhouette',xlabel='Tracts sampled from the same 206')
    for ax in axes:ax.set_xticks([80,120,160,206]);ax.grid(axis='y',alpha=.2)
    axes[0].legend(fontsize=8,frameon=False)
    fig.text(.5,.01,'Bands: +/- 1 SD across 50 subsets. N=206 is the single full dataset. No extrapolation beyond 206.',ha='center',fontsize=8)
    fig.tight_layout(rect=(0,.04,1,1));fig.savefig(output/'01_geographic_sample_curve.png',dpi=170);plt.close(fig)

    keys=['year2025','pooled2024_2025','pooled2023_2025'];names=['2025','2024-25 pooled','2023-25 pooled']
    fig,axes=plt.subplots(1,2,figsize=(12,4.5))
    for recipe,color in colors.items():
        a=cohorts[cohorts.recipe.eq(recipe)].set_index('cohort').loc[keys]
        for ax,col in zip(axes,['silhouette_native','silhouette_reference17']):
            ax.plot(names,a[col],marker='o',color=color,label=recipe)
    axes[0].set(title='More incident records, still 206 tracts',ylabel='Fit-space silhouette')
    axes[1].set(title='Shared original-17 evaluation',ylabel='Reference silhouette')
    for ax in axes:ax.grid(axis='y',alpha=.2)
    axes[0].legend(frameon=False,fontsize=8)
    fig.text(.5,.01,'Land use is held fixed. Pooling changes both record count and the crime period; these are descriptive sensitivity checks.',ha='center',fontsize=8)
    fig.tight_layout(rect=(0,.04,1,1));fig.savefig(output/'02_pooled_years.png',dpi=170);plt.close(fig)

    fig,axes=plt.subplots(1,3,figsize=(13,4))
    for ax,(recipe,color) in zip(axes,colors.items()):
        a=thinning[thinning.recipe.eq(recipe)].silhouette_native
        full=cohorts[cohorts.recipe.eq(recipe)&cohorts.cohort.eq('pooled2023_2025')].iloc[0].silhouette_native
        ax.hist(a,bins=12,color=color,alpha=.75)
        ax.axvline(full,color='black',linestyle='--',label='All pooled records')
        ax.set(title=recipe,xlabel='Fit-space silhouette',ylabel='Subsamples')
        ax.legend(frameon=False,fontsize=8)
    fig.text(.5,.01,'Each draw uses the pooled 2023-25 population but only each tract\'s 2025 number of records. 50 draws; no fabricated tracts.',ha='center',fontsize=8)
    fig.tight_layout(rect=(0,.06,1,1));fig.savefig(output/'03_incident_count_control.png',dpi=170);plt.close(fig)

def main(repeats=50,stability_repeats=30):
    started=time.monotonic();output=ROOT/'outputs';output.mkdir(exist_ok=True,parents=True)
    snapshot=pd.read_csv(ROOT/'data/tract_snapshot.csv',dtype={'GEOID':str}).set_index('GEOID')
    annual=pd.read_csv(ROOT/'data/annual_tract_offense_counts.csv',dtype={'GEOID':str})
    counts={year:annual[annual.year.eq(year)].set_index('GEOID')[OFFENSES].loc[snapshot.index] for year in [2023,2024,2025]}
    data={f'year{year}':matrix_from_counts(snapshot,counts[year]) for year in counts}
    np.testing.assert_allclose(data['year2025'][m.ORIGINAL],snapshot[m.ORIGINAL],rtol=0,atol=1e-12)
    for label,years in [('pooled2024_2025',[2024,2025]),('pooled2023_2025',[2023,2024,2025])]:
        total=sum((counts[y] for y in years))
        data[label]=matrix_from_counts(snapshot,total)
        balanced=data[label].copy()
        balanced[CRIME_COLUMNS]=sum((data[f'year{y}'][CRIME_COLUMNS] for y in years))/len(years)
        data[label.replace('pooled','equal_year')]=balanced
    ref17=StandardScaler().fit(snapshot[m.ORIGINAL])
    ref10=StandardScaler().fit(m.features(snapshot,'engineered10')[0])
    settings={'sample_sizes':[80,120,160,206],'subset_repeats':repeats,'subset_seed_base':81000,
        'snapshot_sha256':hashlib.sha256((ROOT/'data/tract_snapshot.csv').read_bytes()).hexdigest(),
        'N206_repetitions':1,'recipes':RECIPES,'land_use':'Same submitted later land-use snapshot for every crime year; not historical land-use reconstruction.',
        'pooling':'Sum incident counts before shares; equal-year share averaging also reported.',
        'reference_scaling':'Both fixed reference scalers fit once on 2025 data; input coordinates can change with measured crime composition.',
        'incident_count_control':'Multivariate hypergeometric sample, without replacement, from each tract\'s pooled 2023-25 counts, matching its 2025 count. 50 repeats.',
        'stability_repeats':stability_repeats,'stability_seed_base':31000,
        'stability_cohorts':['year2025','pooled2024_2025','pooled2023_2025'],
        'limitations':['N curve cannot establish effects above 206 tracts.','More years are not more independent geographic samples.',
            'Pooling can change composition because of real time trends.','Land use is held fixed at a later date.']}
    (output/'settings.json').write_text(json.dumps(settings,indent=2))
    cohort_rows=[];cohort_labels={}
    with threadpool_limits(limits=1):
        for label,table in data.items():
            for recipe in RECIPES:
                score,labels=measure(table,recipe,ref17,ref10)
                score.update(cohort=label,crime_records=int(table.crime_records.sum()))
                cohort_rows.append(score);cohort_labels[(label,recipe)]=labels
            table.reset_index().to_csv(output/f'tract_table_{label}.csv',index=False)
        cohorts=pd.DataFrame(cohort_rows)
        np.testing.assert_allclose(cohorts[(cohorts.cohort=='year2025')&(cohorts.recipe=='original_ward9')].silhouette_native,.17854214821383613,atol=1e-10)
        cohorts.to_csv(output/'cohort_comparison.csv',index=False)
        pd.DataFrame({f'{c}__{r}':v for (c,r),v in cohort_labels.items()}).to_csv(output/'cohort_assignments.csv')
        print('Cohort comparisons complete.',flush=True)

        curve=[]
        for sample_n in [80,120,160,206]:
            for repeat in range(repeats if sample_n<206 else 1):
                order=np.random.default_rng(81000+repeat).permutation(len(snapshot))
                positions=np.sort(order[:sample_n])
                subset=snapshot.iloc[positions]
                for recipe in RECIPES:
                    score,_=measure(subset,recipe,ref17,ref10)
                    score.update(sample_n=sample_n,repeat=repeat)
                    curve.append(score)
            print('Geographic sample size complete:',sample_n,flush=True)
        curve=pd.DataFrame(curve)
        curve.to_csv(output/'geographic_sample_curve_repeats.csv',index=False)
        flatten(summary(curve,['recipe','sample_n'],['silhouette_native','silhouette_reference17','silhouette_reference10','min_cluster_size'])).to_csv(output/'geographic_sample_curve_summary.csv',index=False)

        total=sum(counts.values())
        target=counts[2025].sum(axis=1).to_numpy()
        pool=total.to_numpy();thinning=[]
        for repeat in range(repeats):
            rng=np.random.default_rng(92000+repeat)
            sampled=np.vstack([rng.multivariate_hypergeometric(row,int(n)) for row,n in zip(pool,target)])
            sampled=pd.DataFrame(sampled,index=snapshot.index,columns=OFFENSES)
            assert np.array_equal(sampled.sum(axis=1).to_numpy(),target)
            table=matrix_from_counts(snapshot,sampled)
            for recipe in RECIPES:
                score,_=measure(table,recipe,ref17,ref10)
                score.update(repeat=repeat,crime_records=int(target.sum()))
                thinning.append(score)
        thinning=pd.DataFrame(thinning)
        thinning.to_csv(output/'incident_count_control_repeats.csv',index=False)
        control_summary=flatten(summary(thinning,['recipe'],['silhouette_native','silhouette_reference17','silhouette_reference10']))
        full=cohorts[cohorts.cohort.eq('pooled2023_2025')].set_index('recipe')
        for col in ['silhouette_native','silhouette_reference17','silhouette_reference10']:
            control_summary[f'full_pool_{col}']=control_summary.recipe.map(full[col])
            control_summary[f'full_minus_thinned_mean_{col}']=control_summary[f'full_pool_{col}']-control_summary[f'{col}_mean']
        control_summary.to_csv(output/'incident_count_control_summary.csv',index=False)
        print('Incident count control complete.',flush=True)

        # Same paired geographic subsamples for 2025 and three-year pooled data.
        stability=[]
        for label in ['year2025','pooled2024_2025','pooled2023_2025']:
            table=data[label]
            for recipe in RECIPES:
                for repeat in range(stability_repeats):
                    positions=np.sort(np.random.default_rng(31000+repeat).choice(len(table),int(.8*len(table)),replace=False))
                    subset=table.iloc[positions]
                    _,new=measure(subset,recipe,ref17,ref10)
                    ari=adjusted_rand_score(cohort_labels[(label,recipe)].loc[subset.index],new)
                    stability.append({'cohort':label,'recipe':recipe,'repeat':repeat,'ARI':ari})
                print('Paired stability complete:',label,recipe,flush=True)
    stability=pd.DataFrame(stability)
    stability.to_csv(output/'paired_stability_repeats.csv',index=False)
    stable=stability.groupby(['cohort','recipe']).ARI.agg(stability_ARI_mean='mean',stability_ARI_sd='std').reset_index()
    cohorts=cohorts.merge(stable,on=['cohort','recipe'],how='left')
    cohorts.to_csv(output/'cohort_comparison.csv',index=False)
    plots(curve,cohorts,thinning,output)
    settings['fits_total']=len(cohorts)+len(curve)+len(thinning)+len(stability)
    settings['elapsed_seconds']=time.monotonic()-started
    (output/'settings.json').write_text(json.dumps(settings,indent=2))
    print('COHORT RESULTS\n',cohorts[['cohort','recipe','crime_records','silhouette_native','silhouette_reference17','stability_ARI_mean']].round(4).to_string(index=False),flush=True)
    print('COUNT CONTROL\n',control_summary[['recipe','silhouette_native_mean','full_pool_silhouette_native','full_minus_thinned_mean_silhouette_native']].round(4).to_string(index=False),flush=True)
    return cohorts,curve,thinning

if __name__=='__main__':main()
