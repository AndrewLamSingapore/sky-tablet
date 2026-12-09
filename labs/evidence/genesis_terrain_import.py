"""Bounded NOAA ETOPO CSV import and sampled modern-terrain connectivity.
No live data retrieval or historical reconstruction; external fetch is explicit.
"""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path
from urllib.parse import quote
from genesis_palaeogeography import sill_levels, MAX_CELLS

DATASET='ETOPO_2022_v1_15s'
HOST='https://oceanwatch.pifsc.noaa.gov/erddap/griddap/'
# NOAA server axes: cell centers, lat -90..90 and lon 0..360, 240 cells/degree.
# Deliberately sampled, not averaged: 0.1 degree step. No native-grid claim.
REGION=(27360, 29040, 11280, 13680, 24) # 24..31 N, 47..57 E, center offset
MAX_BYTES=2_000_000
R=6371008.8

def axes(spec):
    if not isinstance(spec,(list,tuple)) or len(spec)!=5 or any(type(v)!=int for v in spec):
        raise ValueError('Invalid index specification')
    a,b,c,d,s=spec
    if not (0<=a<=b<43200 and 0<=c<=d<86400 and 1<=s<=240 and (b-a)%s==0 and (d-c)%s==0):
        raise ValueError('Invalid index range or stride')
    if ((b-a)//s+1)*((d-c)//s+1)>MAX_CELLS: raise ValueError('Too many cells')
    return [(-90+(i+.5)/240) for i in range(a,b+1,s)],[(j+.5)/240 for j in range(c,d+1,s)]

def request_url(spec=REGION):
    axes(spec);a,b,c,d,s=spec
    return HOST+DATASET+'.csv?'+quote(f'z[{a}:{s}:{b}][{c}:{s}:{d}]',safe=':')

def parse(raw,spec=REGION):
    if not isinstance(raw,bytes) or len(raw)>MAX_BYTES: raise ValueError('CSV size limit')
    lat,lon=axes(spec)
    reader=csv.reader(io.StringIO(raw.decode('utf-8-sig')),strict=True)
    if next(reader,None)!=['latitude','longitude','z']: raise ValueError('Unexpected CSV columns')
    if next(reader,None) not in (['degrees_north','degrees_east','m'],['degrees_north','degrees_east','']): raise ValueError('Unexpected CSV units')
    grid=[]
    for y in lat:
        row=[]
        for x in lon:
            v=next(reader,None)
            if v is None or len(v)!=3: raise ValueError('Incomplete or malformed grid')
            try: yy,xx,z=map(float,v)
            except ValueError as e: raise ValueError('Invalid numeric cell') from e
            if not math.isfinite(yy) or not math.isfinite(xx) or abs(yy-y)>1e-5 or abs(xx-x)>1e-5: raise ValueError('Grid position mismatch')
            if not math.isfinite(z) or not -12000<=z<=10000: raise ValueError('Missing or invalid elevation; fail closed')
            row.append(z)
        grid.append(row)
    if next(reader,None) is not None: raise ValueError('Unexpected extra rows')
    return {'lat':lat,'lon':lon,'grid':grid,'sha256':hashlib.sha256(raw).hexdigest(),'spec':list(spec)}

def cell_area(lat,step_deg):
    # Area of a spherical nominal sample footprint, not surveyed raster area.
    h=step_deg/2
    return R*R*math.radians(step_deg)*(math.sin(math.radians(min(90,lat+h)))-math.sin(math.radians(max(-90,lat-h))))

def analyse(raw,seeds,levels,spec=REGION,origin='local_fixture'):
    if origin not in ('local_fixture','operator_supplied_unverified'): raise ValueError('No authenticated provider origin asserted')
    if not isinstance(levels,list) or not 1<=len(levels)<=20 or any(type(v) not in (int,float) or not math.isfinite(v) or abs(v)>200 for v in levels): raise ValueError('Invalid water levels')
    parsed=parse(raw,spec);g=parsed['grid'];d=sill_levels(g,seeds);step=spec[-1]/240
    areas=[cell_area(y,step) for y in parsed['lat']]; out=[]
    for level in levels:
        counts=[sum(v is not None and v<=level for v in row) for row in d]
        below=[sum(v<=level for v in row) for row in g]
        out.append({'water_level_m':level,'connected_samples':sum(counts),'below_samples':sum(below),'isolated_low_samples':sum(below)-sum(counts),'nominal_connected_footprint_km2':sum(n*a for n,a in zip(counts,areas))/1e6})
    return {'dataset':DATASET,'expected_request_url':request_url(spec),'origin':origin,'response_sha256':parsed['sha256'],'spec':list(spec),'shape':[len(g),len(g[0])],'vertical_reference':'EGM2008 height (provider metadata; CSV alone does not authenticate datum)','step_degrees':step,'seeds':seeds,'scenarios':out,'scientifically_validated':False,'publication_authorized':False,'limitation':'Sampled modern elevation, spherical nominal footprints, user-declared ocean seeds; coarse sampling can miss barriers and channels. No historical datum conversion, source authentication, or archaeological inference.'}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--csv',type=Path);p.add_argument('--seeds',type=Path);p.add_argument('--levels',type=float,nargs='+',default=[-120,-60,-20,0,1]);a=p.parse_args()
    if a.csv is None:
        print(request_url());return
    if a.seeds is None:p.error('Explicit reviewed boundary seed index pairs required')
    try:
        with a.csv.open('rb') as f:raw=f.read(MAX_BYTES+1)
        with a.seeds.open('rb') as f:s=f.read(65537)
        if len(s)>65536:raise ValueError('Seed file too large')
        print(json.dumps(analyse(raw,json.loads(s),a.levels,origin='operator_supplied_unverified'),indent=2,allow_nan=False))
    except (OSError,ValueError,csv.Error,RecursionError) as e:p.error(str(e))
if __name__=='__main__':main()
