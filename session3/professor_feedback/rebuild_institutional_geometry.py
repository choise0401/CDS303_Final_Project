"""Audit the supplied institutional polygons within the existing Cluster 4 tracts."""
import csv
import json
import argparse
from collections import defaultdict
from pathlib import Path

from osgeo import gdal, ogr, osr

gdal.UseExceptions()
ROOT = Path(__file__).resolve().parent
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--land-zip',type=Path,required=True,help='Archived Existing_Land_Use shapefile ZIP')
parser.add_argument('--tract-zip',type=Path,required=True,help='Archived tl_2025_11_tract ZIP')
args=parser.parse_args()
label_path=ROOT/'tables/all_model_labels.csv'
assert label_path.exists(), 'Run session3_revised.ipynb first to reproduce baseline labels.'
labels = {r['GEOID']: int(r['A_2025_Ward9']) for r in csv.DictReader(open(label_path))}
snapshot = {r['GEOID']: r for r in csv.DictReader(open(ROOT/'data/tract_snapshot.csv'))}
land_path=args.land_zip.resolve()
tract_path=args.tract_zip.resolve()
assert land_path.exists() and tract_path.exists()
land_ds = ogr.Open('/vsizip/'+str(land_path)+'/Existing_Land_Use.shp')
tract_ds = ogr.Open('/vsizip/'+str(tract_path)+'/tl_2025_11_tract.shp')
land = land_ds.GetLayer()
tracts = tract_ds.GetLayer()

def srs(code):
    obj = osr.SpatialReference()
    obj.ImportFromEPSG(code)
    obj.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    return obj

equal_area = srs(5070)
land_srs = land.GetSpatialRef().Clone()
tract_srs = tracts.GetSpatialRef().Clone()
for sr in [land_srs, tract_srs]:
    sr.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
land_to_area = osr.CoordinateTransformation(land_srs, equal_area)
tract_to_area = osr.CoordinateTransformation(tract_srs, equal_area)
area_to_land = osr.CoordinateTransformation(equal_area, land_srs)

def polygon_parts(geometry):
    if geometry is None or geometry.IsEmpty():
        return
    if ogr.GT_Flatten(geometry.GetGeometryType()) == ogr.wkbPolygon:
        yield geometry
    elif geometry.GetGeometryCount():
        for i in range(geometry.GetGeometryCount()):
            yield from polygon_parts(geometry.GetGeometryRef(i))

def polygon_union(items):
    multi = ogr.Geometry(ogr.wkbMultiPolygon)
    for geom in items:
        for part in polygon_parts(geom):
            multi.AddGeometry(part)
    return multi.UnionCascaded() if not multi.IsEmpty() else multi

rows = []
checks = []
for tract_feature in tracts:
    geoid = tract_feature['GEOID']
    if labels.get(geoid) != 4:
        continue
    boundary = tract_feature.GetGeometryRef().Clone().MakeValid()
    boundary.Transform(tract_to_area)
    spatial_filter = boundary.Clone()
    spatial_filter.Transform(area_to_land)
    land.SetSpatialFilter(spatial_filter)
    institutional = defaultdict(list)
    other = []
    descriptions = {}
    raw_counts = defaultdict(int)
    lots = defaultdict(set)
    for feature in land:
        geom = feature.GetGeometryRef()
        if geom is None or geom.IsEmpty():
            continue
        geom = geom.Clone().MakeValid()
        geom.Transform(land_to_area)
        if not geom.Intersects(boundary):
            continue
        geom = geom.Intersection(boundary)
        if geom is None or geom.IsEmpty() or geom.GetArea() <= 0:
            continue
        if feature['PRIMARYLU'] == 'Institutional':
            code = feature['USECODE']
            institutional[code].append(geom)
            descriptions[code] = feature['DESCRIPTIO']
            raw_counts[code] += 1
            lots[code].add(feature['SSL'])
        else:
            other.append(geom)
    code_unions = {code: polygon_union(items) for code, items in institutional.items()}
    whole = polygon_union(code_unions.values())
    noninstitutional = polygon_union(other)
    exclusive = whole.Difference(noninstitutional)
    # Different institutional use codes can overlap. Keep that area unresolved.
    unresolved_parts = []
    codes = list(code_unions)
    for i, a in enumerate(codes):
        for b in codes[i+1:]:
            intersection = code_unions[a].Intersection(code_unions[b]).Intersection(exclusive)
            if intersection is not None and not intersection.IsEmpty() and intersection.GetArea() > 0:
                unresolved_parts.append(intersection)
    unresolved = polygon_union(unresolved_parts)
    area_total = exclusive.GetArea()
    allocated = unresolved.GetArea()
    for code, geometry in code_unions.items():
        area = geometry.Intersection(exclusive).Difference(unresolved).GetArea()
        allocated += area
        rows.append({'GEOID':geoid,'cluster':4,'USECODE':code,'DESCRIPTION':descriptions[code],
                     'raw_polygon_rows_intersecting':raw_counts[code],
                     'unique_SSL_intersecting':len(lots[code]),'exclusive_area_m2':area,
                     'share_of_exclusive_institutional_pct':100*area/area_total if area_total else None})
    if unresolved.GetArea() > 0:
        rows.append({'GEOID':geoid,'cluster':4,'USECODE':'UNRESOLVED','DESCRIPTION':'Overlapping institutional use codes',
                     'raw_polygon_rows_intersecting':None,'unique_SSL_intersecting':None,
                     'exclusive_area_m2':unresolved.GetArea(),
                     'share_of_exclusive_institutional_pct':100*unresolved.GetArea()/area_total if area_total else None})
    expected = float(snapshot[geoid]['mapped_area_m2'])*float(snapshot[geoid]['land_institutional_area_share'])/100
    checks.append({'GEOID':geoid,'institutional_area_m2':area_total,'snapshot_institutional_area_m2':expected,
                   'difference_m2':area_total-expected,'allocation_difference_m2':allocated-area_total,
                   'institutional_code_overlap_m2':unresolved.GetArea()})
    print(geoid,'area',round(area_total,1),'snapshot difference',round(area_total-expected,5),flush=True)

assert len(checks)==15
assert max(abs(r['difference_m2']) for r in checks)<1, 'Source geometry differs from the submitted snapshot.'
assert max(abs(r['allocation_difference_m2']) for r in checks)<1
for name, data in [('institutional_subtypes_cluster4.csv',rows),('institutional_spatial_checks.csv',checks)]:
    with open(ROOT/'data'/name,'w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(data[0]));writer.writeheader();writer.writerows(data)
print(json.dumps({'tracts':len(checks),'max_snapshot_difference_m2':max(abs(r['difference_m2']) for r in checks),
                  'max_allocation_difference_m2':max(abs(r['allocation_difference_m2']) for r in checks)}),flush=True)
