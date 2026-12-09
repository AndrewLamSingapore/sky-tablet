"""Static ocean-connected inundation sensitivity, not palaeogeographic validation."""
import heapq
import math
from collections import deque

MAX_CELLS = 100_000

def number(x):
    if type(x) not in (int, float) or not math.isfinite(x) or abs(x)>100_000:
        raise ValueError('Expected finite bounded elevation in metres')
    return float(x)

def validate(grid, seeds):
    if not isinstance(grid, list) or not grid or not isinstance(grid[0], list) or not grid[0]:
        raise ValueError('Expected nonempty rectangular grid')
    h,w=len(grid),len(grid[0])
    if h*w>MAX_CELLS or any(not isinstance(r,list) or len(r)!=w for r in grid):
        raise ValueError('Invalid grid dimensions')
    z=[[None if v is None else number(v) for v in row] for row in grid]
    if not isinstance(seeds,list) or not seeds or len(seeds)>h*w:
        raise ValueError('Explicit ocean seeds required')
    s=set()
    for p in seeds:
        if not isinstance(p,(tuple,list)) or len(p)!=2 or any(type(x) is not int for x in p):
            raise ValueError('Invalid seed coordinates')
        i,j=p
        if not 0<=i<h or not 0<=j<w or (i not in (0,h-1) and j not in (0,w-1)) or z[i][j] is None:
            raise ValueError('Ocean seed must be a known boundary cell')
        if (i,j) in s: raise ValueError('Duplicate seed')
        s.add((i,j))
    return z,s

def neighbours(i,j,h,w):
    for r,c in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)):
        if 0<=r<h and 0<=c<w: yield r,c

def sill_levels(grid,seeds):
    """Minimum water elevation needed for a four-connected path to an ocean seed."""
    z,s=validate(grid,seeds);h,w=len(z),len(z[0]);d=[[math.inf]*w for _ in z];q=[]
    for i,j in s:
        d[i][j]=z[i][j];heapq.heappush(q,(d[i][j],i,j))
    while q:
        v,i,j=heapq.heappop(q)
        if v!=d[i][j]:continue
        for r,c in neighbours(i,j,h,w):
            if z[r][c] is None:continue
            a=max(v,z[r][c])
            if a<d[r][c]:d[r][c]=a;heapq.heappush(q,(a,r,c))
    return [[None if not math.isfinite(v) else v for v in row] for row in d]

def analyse(grid,seeds,level,vertical_margin=0,cell_area_m2=1):
    """Uniform level + bounded vertical sensitivity. No probability interpretation."""
    z,s=validate(grid,seeds);level=number(level);margin=number(vertical_margin)
    if margin<0 or type(cell_area_m2) not in (int,float) or not math.isfinite(cell_area_m2) or not 0<cell_area_m2<=1e12:
        raise ValueError('Invalid uncertainty margin or constant cell area')
    # Constant elevation and level perturbations are equivalent to level offsets.
    d=sill_levels(z,list(s));known=sum(x is not None for row in z for x in row)
    results=[]
    for water in (level-margin,level,level+margin):
        below=sum(x is not None and x<=water for row in z for x in row)
        connected=sum(x is not None and x<=water for row in d for x in row)
        results.append({'water_level_m':water,'below_threshold_cells':below,'ocean_connected_cells':connected,
          'isolated_low_cells':below-connected,'connected_area_m2':connected*cell_area_m2})
    return {'known_cells':known,'unknown_cells':len(z)*len(z[0])-known,'sill_levels_m':d,'scenarios':results,
      'scientifically_validated':False,'publication_authorized':False,
      'limitation':'Static 4-neighbour connectivity; unknown cells block paths; constant equal-area cells only; not time-dependent flow, a calibrated uncertainty estimate, or a historical shoreline.'}
