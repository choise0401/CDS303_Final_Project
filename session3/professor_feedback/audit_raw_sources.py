"""Optional raw-file audit adapted from the teammate temporal extension.

Never replace the archived shift cube or combine export snapshots. The first CSV
must match the submitted baseline; optional later exports are diagnostic only.
"""
from pathlib import Path
import argparse
import hashlib
import pandas as pd
import numpy as np

SHIFTS=['DAY','EVENING','MIDNIGHT']
BASELINE_HASHES={
 '0532b816260207e849ba23a52630ce83bc22dc99852e93cf0f31e9bc2a8b7f89',
 '93f4659820d18c941e3b08734660725ca49e245c980ea00d21b52d6dc61a83a7',
}

def shift_from_time(time):
    minute=time.dt.hour*60+time.dt.minute
    return np.select([minute.between(421,900),minute.between(901,1380)],
                     SHIFTS[:2],default='MIDNIGHT')

def audit_directory(crime_dir,root=None,assignment_audit=None,alternative=None):
    root=Path(root) if root is not None else Path(__file__).resolve().parent
    crime_dir=Path(crime_dir)
    assignment_audit=Path(assignment_audit) if assignment_audit else root.parents[1]/'session2/crime_assignment_audit.csv'
    if not assignment_audit.exists():
        raise FileNotFoundError('Clone the full repository or supply the Project 2 assignment audit explicitly.')
    snapshot=pd.read_csv(root/'data/tract_snapshot.csv',dtype={'GEOID':str}).set_index('GEOID')
    counts=pd.read_csv(root/'data/tract_crime_counts.csv',dtype={'GEOID':str}).set_index('GEOID').loc[snapshot.index]
    old=pd.read_csv(assignment_audit,dtype=str)
    previous=(old.CCN+'/'+old.original_tract.fillna('-')).value_counts()
    cube=pd.read_csv(root/'data/shift_counts.csv',dtype={'GEOID':str})
    paths=[crime_dir/'Crime_Incidents_in_2025.csv',crime_dir/'Crime_Incidents_in_2025 (1).csv',crime_dir/'Crime_Incidents_-_2025.csv']
    if alternative is not None:paths[2]=Path(alternative)
    if not paths[0].exists():raise FileNotFoundError(paths[0])
    results=[]
    for path in paths:
        if not path.exists():continue
        raw=pd.read_csv(path,dtype=str)
        report=pd.to_datetime(raw.REPORT_DAT,utc=True,errors='coerce').dt.tz_convert('America/New_York')
        start=pd.to_datetime(raw.START_DATE,utc=True,errors='coerce').dt.tz_convert('America/New_York')
        end=pd.to_datetime(raw.END_DATE,utc=True,errors='coerce').dt.tz_convert('America/New_York')
        tract=raw.CENSUS_TRACT.str.strip().str.zfill(6)
        geoid='11001'+tract
        eligible=report.dt.year.eq(2025)
        keep=eligible & geoid.isin(snapshot.index)
        observed=pd.crosstab(geoid[keep],raw.OFFENSE[keep])
        delta=observed.sub(counts,fill_value=0).fillna(0)
        cases=(raw.CCN+'/'+tract.fillna('-')).value_counts()
        row=dict(file=path.name,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
            rows=len(raw),invalid_report=report.isna().sum(),outside_year=(~eligible).sum(),
            homicides_at_0000=(raw.OFFENSE.eq('HOMICIDE') & report.dt.strftime('%H:%M').eq('00:00')).sum(),
            missing_start=start.isna().sum(),missing_end=end.isna().sum(),reversed_interval=(end<start).sum(),
            missing_shift=raw.SHIFT.isna().sum(),missing_offense=raw.OFFENSE.isna().sum(),missing_ccn=raw.CCN.isna().sum(),
            repeated_ccn_rows=raw.CCN.duplicated(False).sum(),duplicate_rows=raw.duplicated().sum(),duplicate_objectid=raw.OBJECTID.duplicated().sum(),
            missing_tract=tract.isna().sum(),unmatched_code=(tract.notna() & ~geoid.isin(snapshot.index)).sum(),
            matched=keep.sum(),case_tract_abs_diff=cases.sub(previous,fill_value=0).abs().sum(),
            changed_tracts=delta.ne(0).any(axis=1).sum(),absolute_cell_diff=delta.abs().sum().sum(),
            report_disagreements=(raw.SHIFT!=shift_from_time(report)).sum(),
            start_disagreements=(raw.SHIFT!=shift_from_time(start)).sum())
        if path==paths[0]:
            assert row['sha256'] in BASELINE_HASHES,'Unknown baseline bytes: preserve the archived inputs and inspect this export separately.'
            assert row['case_tract_abs_diff']==0 and delta.eq(0).all().all(),'Baseline case/tract multiplicities or offense totals differ.'
            assert raw.SHIFT.isin(SHIFTS).all() and raw.OBJECTID.is_unique
            matched=raw.loc[keep,['OFFENSE','SHIFT']].assign(GEOID=geoid[keep],weekend=report[keep].dt.dayofweek>=5)
            regenerated=matched.groupby(['GEOID','OFFENSE','SHIFT']).agg(records=('weekend','size'),weekend=('weekend','sum')).reset_index()
            pd.testing.assert_frame_equal(regenerated,cube,check_dtype=False)
        results.append(row)
    result=pd.DataFrame(results)
    (root/'tables').mkdir(exist_ok=True)
    # Keep the teammate's complete three-extract archived audit intact.
    result.to_csv(root/'tables/raw_snapshot_recheck.csv',index=False)
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--crime-dir',type=Path,required=True)
    parser.add_argument('--assignment-audit',type=Path)
    parser.add_argument('--crime-alt',type=Path)
    args=parser.parse_args()
    print(audit_directory(args.crime_dir,assignment_audit=args.assignment_audit,alternative=args.crime_alt).T.to_string())
