import json, math, sys
from pathlib import Path
from collections import Counter
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

def run(path, exact=True):
    blob=Path(path).read_bytes()
    n=int.from_bytes(blob[80:84],'little')
    if len(blob)!=84+50*n or n==0:
        raise ValueError(f'not a nonempty binary STL: {path}')
    records=np.frombuffer(blob,offset=84,count=n,dtype=np.dtype([('no','<f4',(3,)),('tri','<f4',(3,3)),('att','<u2')]))
    t=records['tri'].astype('float64')
    if not np.isfinite(t).all(): raise ValueError('nonfinite coordinates')
    p,inv=np.unique(t.reshape(-1,3),axis=0,return_inverse=True)
    f=inv.reshape(-1,3)
    x,y,z=t[:,0],t[:,1],t[:,2]
    faces=[tuple(row) for row in f.tolist()]
    area_vec=np.cross(y-x,z-x)
    areas=np.linalg.norm(area_vec,axis=1)*0.5
    volume=float(np.einsum('ij,ij->i',x,np.cross(y,z)).sum()/6.0)
    count=Counter(); wind=Counter()
    root=list(range(len(p)))
    def find(a):
        while root[a]!=a:
            root[a]=root[root[a]]
            a=root[a]
        return a
    for a,b,c in faces:
        for i,j in [(a,b),(b,c),(c,a)]:
            k=(min(i,j),max(i,j));count[k]+=1;wind[k]+=1 if i<j else -1
            r,s=find(i),find(j)
            if r!=s:root[r]=s
    unique_faces={tuple(sorted(fa)) for fa in faces}
    unchecked_adjacent=int(n)
    cross=None
    if exact:
        tree=BVHTree.FromPolygons(p.tolist(),faces,all_triangles=True,epsilon=0.0)
        cross=0
        for a,b in tree.overlap(tree):
            if a>=b: continue
            fa,fb=faces[a],faces[b]
            if not any(i in fb for i in fa): cross+=1
    low=p.min(axis=0);high=p.max(axis=0)
    return dict(name=Path(path).name,triangles=n,vertices=len(p),min=low.tolist(),max=high.tolist(),extent=(high-low).tolist(),
        shells=len({find(i) for i in range(len(p))}), boundary=sum(c==1 for c in count.values()),
        nonmanifold=sum(c>2 for c in count.values()), winding=sum(w!=0 for w in wind.values()),
        degenerate=int((areas<1e-10).sum()), duplicates=n-len(unique_faces),
        nonadjacent_intersection_pairs=cross,area_mm2=float(areas.sum()),
        volume_mm3=volume,mass_g_13_4=volume*.0134)

if __name__=="__main__":
    args=sys.argv[sys.argv.index('--')+1:]
    print('CAD_STL_JSON='+json.dumps([run(p) for p in args]))
