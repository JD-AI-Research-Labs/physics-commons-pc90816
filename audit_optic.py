"""Finite consistency checks of the local expressions (O2), (O5) and (O7)."""
import numpy as np
from math import pi
a=.5
m=(1+a*a/2)**-1
b=-m**3*(2*a*a/(2*pi)**2+2*(a*a/4)**2/(4*pi)**2)
n=np.r_[np.arange(-6,0),1:7]
def rho(h): return np.select([h==0,abs(h)==1,abs(h)==2],[1+a*a/2,a,a*a/4],default=0.)
r=rho(n)
B=rho(n[:,None]-n)
def g(x):
    d=np.diag((2*pi*n+np.sqrt(complex(x)))**2)
    t=m*x
    for _ in range(8):
        t=x/(1/m+t*r.dot(np.linalg.solve(d-t*B,r)))
    return t
def newton(f,v):
    for _ in range(5): v-=1e-5*f(v)/(f(v+1e-5)-f(v))
    return v
print('m, beta',m,b)
for t in (.04,.02,.01):
    print('t, measured beta',t, (g(t)-m*t)/t**2)
    u=newton(lambda z:g(t)+g(-t-z)+z,-2*b*t*t/(1-m))
    print('uniaxial measured and predicted',u/t**2,-2*b/(1-m))
    v=newton(lambda v:g(t)+g(t*v)+g(-t*(1+v)),np.exp(2j*pi/3))
    print('isotropic v',v)
for k in range(10):
    rng=np.random.default_rng(k)
    normal=lambda n:rng.normal(size=n)+1j*rng.normal(size=n)
    D=normal((3,3))
    u=normal(3)
    p=u.dot(u)
    t=normal(1)[0]
    A=np.linalg.inv(D)
    left=np.linalg.det(p*np.eye(3)-np.outer(u,u)-t*D)/(-t*np.linalg.det(D))
    right=t*t-t*(p*np.trace(A)-u.dot(A.dot(u)))+p*u.dot(D.dot(u))/np.linalg.det(D)
    assert abs(left-right)<1e-10
