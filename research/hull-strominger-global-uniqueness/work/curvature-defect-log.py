# /// script
# dependencies = ["sympy"]
# ///
"""Exact adapted curvature of the logarithmic model in curvature-defect-test.md.

Run with `uv run curvature-defect-log.py`. The output includes the six
independent components, both before and after setting the smoothing to zero.
"""

import sympy as s
from itertools import product
z,zb,w,wb=s.symbols('z zb w wb');f=s.Function('f');g=s.Function('g');v=w*wb
U=((z+zb)/2)**2*f(v)+g(v);Z=[z,w];ZB=[zb,wb]
K=s.Matrix(2,2,lambda i,j:s.diff(U,Z[i],ZB[j]))
C=[s.Matrix(2,2,lambda j,k:s.diff(K[j,k],Z[i])) for i in range(2)]
D=[[[[s.diff(K[k,l],Z[i],ZB[j]) for l in range(2)] for k in range(2)] for j in range(2)] for i in range(2)]
x,M,L,d=s.symbols('x M L d',positive=True)
ff=[1/L];gg=[2*M*(L+1)]
for j in range(4):
 ff.append(s.factor(s.diff(ff[-1],M)-s.diff(ff[-1],L)/(2*M)))
 gg.append(s.factor(s.diff(gg[-1],M)-s.diff(gg[-1],L)/(2*M)))
def sub(expr):
 for obj in list(expr.atoms(s.Subs)):
  inner=obj.expr
  if isinstance(inner,s.Derivative):
   fun=inner.expr.func;n=len(inner.variables)
   expr=expr.subs(obj,(ff if fun==f else gg)[n])
 expr=expr.subs({f(v):ff[0],g(v):gg[0]})
 return s.factor(expr.subs({z:x,zb:x,w:s.sqrt(M-d),wb:s.sqrt(M-d)}))
K=K.applyfunc(sub);C=[q.applyfunc(sub) for q in C]
D=[[[[sub(D[i][j][k][l]) for l in range(2)] for k in range(2)] for j in range(2)] for i in range(2)]
I=s.simplify(K.inv());rho=s.factor(K.det());print('rho',rho,flush=True)
R=[[[[s.factor(-D[i][j][k][l]+sum(C[i][k,q]*I[p,q]*C[j][l,p] for p,q in product(range(2),repeat=2))) for l in range(2)] for k in range(2)] for j in range(2)] for i in range(2)]
B=s.Matrix([[s.sqrt(2*L),-x*s.sqrt(M-d)/(M*L*s.sqrt(2*L*rho))],[0,1/s.sqrt(2*L*rho)]])
for inds in [(0,0,0,0),(0,0,0,1),(0,1,0,1),(0,0,1,1),(0,1,1,1),(1,1,1,1)]:
 aa,bb,cc,dd=inds
 val=s.factor(sum(R[i][j][k][l]*B[i,aa]*B[j,bb]*B[k,cc]*B[l,dd] for i,j,k,l in product(range(2),repeat=4)))
 print(inds,'d0',s.factor(val.subs(d,0)),'general',val,flush=True)
