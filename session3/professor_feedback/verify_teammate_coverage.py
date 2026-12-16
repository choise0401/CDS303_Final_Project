"""Reconcile every saved table from the pinned teammate temporal analysis."""
from pathlib import Path
import hashlib
import pandas as pd

TABLES=['associations','correlations','offense_shifts','pca','scores','shift_counts',
        'sizes','snapshot_audit','timing','tract_features','ward_labels','ward_profiles']

def verify(root=None,source=None):
    root=Path(root) if root is not None else Path(__file__).resolve().parent
    source=Path(source) if source is not None else root.parent/'extension/tables'
    results=[]
    for name in TABLES:
        original=source/f'{name}.csv'
        generated=root/('data' if name in ['shift_counts','snapshot_audit'] else 'tables')/f'{name}.csv'
        a=pd.read_csv(original,dtype={'GEOID':str})
        b=pd.read_csv(generated,dtype={'GEOID':str})
        ordering='Original order'
        if name=='sizes':
            keys=['Model','Space','Method','K','Group']
            a=a.sort_values(keys).reset_index(drop=True)
            b=b.sort_values(keys).reset_index(drop=True)
            ordering='Sorted by model/space/method/K/group; value_counts ties can reorder rows'
        pd.testing.assert_frame_equal(a,b,check_dtype=False,rtol=1e-10,atol=1e-10)
        results.append({'Table':name,'Rows':len(a),'Columns':len(a.columns),
            'Status':'MATCH','Ordering':ordering,'Numeric tolerance':1e-10,
            'Reference commit':'d55acdb32b642d285f214fe667805cefade07a99'})
    result=pd.DataFrame(results)
    result.to_csv(root/'tables/teammate_result_reproduction.csv',index=False)
    return result

if __name__=='__main__':print(verify().to_string(index=False))
