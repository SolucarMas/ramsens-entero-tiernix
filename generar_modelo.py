import numpy as np, trimesh as tm, math, os
from scipy.interpolate import CubicSpline, PchipInterpolator
from trimesh.visual.material import PBRMaterial
from trimesh.visual import TextureVisuals
out=os.path.dirname(os.path.abspath(__file__))
# Coordinates traced from the front photograph, in approximate millimetres.
def P(x,y,z=0): return np.array([(x-224)/10,(330-y)/10,z],float)
metals={
'polished':([220,211,193,255],.25), 'skin':([190,181,165,255],.34),
'scales':([224,215,198,255],.29), 'head':([216,205,186,255],.28),
'groove':([108,99,85,255],.42), 'eye':([74,66,55,255],.28)}
parts={k:[] for k in metals}
def add(k,v,f):
 m=tm.Trimesh(vertices=v,faces=f,process=False); parts[k].append(m); return m

def sweep(centers,w,h,k='polished',sides=24,closed=False,flat=1.):
 c=np.array(centers); n=len(c); w=np.broadcast_to(w,(n,)); h=np.broadcast_to(h,(n,));
 t=np.roll(c,-1,axis=0)-np.roll(c,1,axis=0) if closed else np.gradient(c,axis=0)
 t/=np.linalg.norm(t,axis=1)[:,None]; a=np.cross([0,0,1],t); a/=np.linalg.norm(a,axis=1)[:,None]; b=np.cross(t,a)
 ang=np.arange(sides)*2*np.pi/sides; co=np.sign(np.cos(ang))*abs(np.cos(ang))**flat; si=np.sign(np.sin(ang))*abs(np.sin(ang))**flat
 v=c[:,None,:]+a[:,None,:]*w[:,None,None]*co[None,:,None]+b[:,None,:]*h[:,None,None]*si[None,:,None]
 f=[]
 for i in range(n if closed else n-1):
  j=(i+1)%n
  for q in range(sides):
   r=(q+1)%sides; f.extend([(i*sides+q,i*sides+r,j*sides+r),(i*sides+q,j*sides+r,j*sides+q)])
 v=v.reshape(-1,3)
 if not closed:
  v=np.vstack([v,c[0],c[-1]])
  for q in range(sides):
   r=(q+1)%sides; f.extend([(n*sides,r,q),(n*sides+1,(n-1)*sides+q,(n-1)*sides+r)])
 m=add(k,v,f)
 if m.volume<0: m.invert()
 return c,t,a,b

def curve(points,n=160):
 p=np.array(points); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; cs=CubicSpline(d,p,axis=0,bc_type='natural'); u=np.linspace(0,d[-1],n); return cs(u)
# outer frame, subtly oval as photographed, flattened rounded metal cross section
th=np.arange(256)*2*np.pi/256
center=P(224,330,0)
ring=center+np.c_[14.45*np.cos(th),14.02*np.sin(th),np.zeros_like(th)]
sweep(ring,1.00,.63,closed=True,sides=32,flat=.70)
# five pointed open pentagram. Each polished strip has lightly changing thickness and relief.
star=[P(224,194),P(361,302),P(308,444),P(138,444),P(85,291)]
# segment in pentagram order, with projected depths giving over-under effect
for i,j,zs in [(0,2,[.12,.10,.28,.12]),(2,4,[.05,-.13,.11,.05]),(4,1,[.03,.05,-.10,.06]),(1,3,[.08,.35,.42,.02]),(3,0,[.06,.21,.28,.10])]:
 a,b=star[i],star[j]; u=np.linspace(0,1,80); c=a[None,:]*(1-u[:,None])+b[None,:]*u[:,None]; c[:,2]=PchipInterpolator([0,.35,.65,1],zs)(u)
 # slight hand-finished bow
 normal=np.array([-(b-a)[1],(b-a)[0],0]); normal/=np.linalg.norm(normal); c+=np.sin(np.pi*u)[:,None]*normal[None,:]*.24
 w=.78+.17*np.sin(np.pi*u)+.15*np.cos(2*np.pi*u)**2
 sweep(c,w,.50,sides=24,flat=.63)
# top circular jump loop
th=np.arange(112)*2*np.pi/112; eyelet=P(227,158,.05)+np.c_[1.92*np.cos(th),2.09*np.sin(th),0*th]
sweep(eyelet,.57,.52,closed=True,sides=24)
sweep(curve([P(226,180),P(227,184),P(225,190)],24),.85,.63,sides=20,flat=.75)
# tapered folded bail in the vertical/depth plane, with a true opening for a chain.
# broad at top, slender at the base. The front and rear arms are connected.
q=np.arange(160)*2*np.pi/160
c=np.c_[.14+.15*np.cos(q),20.9+3.13*np.cos(q),.40+1.62*np.sin(q)]
# local width is across x; radial thickness is in the YZ plane
v=[]; f=[]; ns=24
for i,ang in enumerate(q):
 wid=1.28+.73*(np.cos(ang)+1)/2
 rad=np.array([0,np.cos(ang)/3.13,np.sin(ang)/1.62]);rad/=np.linalg.norm(rad)
 for j in range(ns):
  ang2=j*2*np.pi/ns; ca=np.sign(np.cos(ang2))*abs(np.cos(ang2))**.56; sa=np.sign(np.sin(ang2))*abs(np.sin(ang2))**.70
  v.append(c[i]+np.array([wid*ca,0,0])+rad*.38*sa)
for i in range(len(q)):
 for j in range(ns):
  a=i*ns+j;b=i*ns+(j+1)%ns;d=((i+1)%len(q))*ns+j;e=((i+1)%len(q))*ns+(j+1)%ns;f.extend([(a,b,e),(a,e,d)])
m=add('polished',v,f); m.fix_normals()
# continuous snake: tail -> lower coil -> right coil -> across central area -> upper loop -> head.
raw=[(153,524,.65,.18),(169,511,.75,.44),(178,486,1.02,.68),(181,465,1.20,1.05),(205,448,1.12,1.38),(240,441,1.05,1.47),(270,428,.96,1.47),(297,405,.72,1.50),(313,379,.54,1.46),(310,356,-.46,1.28),(294,342,-.65,1.17),(273,350,-.58,1.22),(247,354,.32,1.29),(218,353,1.03,1.49),(190,344,1.38,1.62),(167,325,1.31,1.64),(153,301,1.12,1.62),(157,273,1.17,1.60),(174,251,1.12,1.65),(199,240,-.48,1.52),(225,240,-.45,1.40),(248,248,.45,1.47),(263,267,1.18,1.64),(265,289,1.48,1.62),(255,309,1.56,1.60),(243,324,1.62,1.33),(237,333,1.54,.68)]
p=np.array([P(x,y,z) for x,y,z,w in raw]); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; cs=CubicSpline(d,p,axis=0,bc_type='natural'); ws=PchipInterpolator(d,[v[3] for v in raw]); u=np.linspace(0,d[-1],460); c=cs(u); w=ws(u); h=.58*w+.11
_,t,a,b=sweep(c,w,h,'skin',sides=36)
# scales made as individually modelled, raised, tapered overlapping metal plates.
def local(s):
 pos=cs(s); tangent=cs(s,1); tangent/=np.linalg.norm(tangent); side=np.cross([0,0,1],tangent); side/=np.linalg.norm(side); front=np.cross(tangent,side); return pos,tangent,side,front,float(ws(s)),float(ws(s)*.58+.11)
def plate(s,angle,ell,aw,k='scales',lift=.12):
 # leaf-shaped domed patch on the true elliptical snake surface, with tapered rear tip
 nv=10; nr=4; vv=[]; ff=[]
 for ir in range(nr+1):
  rr=ir/nr
  for j in range(nv):
   ph=j*2*np.pi/nv; along=rr*np.cos(ph); cross=rr*np.sin(ph)*(1-.24*along)
   su=np.clip(s+ell*along,0,d[-1]); an=angle+aw*cross; pos,tt,aa,bb,ww,hh=local(su)
   bump=.025+lift*(1-rr**2)*(.92+.08*np.cos(ph)); vv.append(pos+aa*(ww+bump)*np.cos(an)+bb*(hh+bump)*np.sin(an))
 for ir in range(nr):
  for j in range(nv):
   j2=(j+1)%nv; f0=ir*nv+j;f1=ir*nv+j2;f2=(ir+1)*nv+j2;f3=(ir+1)*nv+j;ff.extend([(f0,f1,f2),(f0,f2,f3)])
 # patch outward normals; double-sided material makes fine edges visible
 add(k,vv,ff)
# Staggered rows wrap around the entire body; tail scales get proportionally smaller.
s=.48; row=0; head_start=d[-1]-3.4
while s<head_start:
 ww=float(ws(s)); spacing=.58 if ww>.95 else max(.25,ww*.58)
 count=max(5,int(round(2*np.pi*ww/.66)))
 for j in range(count):
  ang=(j+(row%2)*.5)*2*np.pi/count
  plate(s,ang,spacing*.68,2*np.pi/count*.48,lift=min(.145,ww*.12))
 s+=spacing;row+=1
# Head shields, larger and smoother than body scales.
for off,angs in [(2.85,[.30,1.00,1.72,2.45,3.10,4.0,5.2]),(2.1,[.1,.80,1.56,2.35,3.05,4.3,5.2]),(1.35,[.40,1.22,2.02,2.82,4.7]),(.63,[.75,1.62,2.50,4.7])]:
 for an in angs: plate(d[-1]-off,an,.45,.36,'head',.10)
# Eyes: small cast rims and dark recesses, on each side of the head.
def ellipsoid(center, axes, scales,k):
 m=tm.creation.icosphere(subdivisions=2,radius=1); m.vertices=(m.vertices*np.array(scales))@np.array(axes).T+center; parts[k].append(m)
for side_sign in [-1,1]:
 s=d[-1]-1.15; pos,tt,aa,bb,ww,hh=local(s); an=.58 if side_sign==1 else np.pi-.58; outward=aa*np.cos(an)+bb*np.sin(an); tang=np.cross(outward,tt); tang/=np.linalg.norm(tang); axes=np.stack([tt,tang,outward],axis=1); loc=pos+aa*ww*np.cos(an)+bb*hh*np.sin(an)
 ellipsoid(loc,axes,[.34,.25,.12],'head'); ellipsoid(loc+outward*.105,axes,[.18,.12,.055],'eye')
# mouth creases along each side of the tapered snout, set on the snake surface
for an in [.22,np.pi-.22]:
 points=[]
 for s in np.linspace(d[-1]-1.75,d[-1]-.16,25):
  pos,tt,aa,bb,ww,hh=local(s); points.append(pos+aa*(ww+.01)*np.cos(an)+bb*(hh+.01)*np.sin(an))
 sweep(points,.045,.035,'groove',sides=10)
# Export in metres (glTF convention) and center geometry for orbit controls.
scene=tm.Scene(); bbox=np.array([np.min([m.bounds[0] for ms in parts.values() for m in ms],axis=0),np.max([m.bounds[1] for ms in parts.values() for m in ms],axis=0)]); center=(bbox[0]+bbox[1])/2
for k,ms in parts.items():
 if not ms: continue
 m=tm.util.concatenate(ms); m.vertices=(m.vertices-center)*.001
 # Correct side orientation for the surface relief by selecting double sided material.
 rgba,rough=metals[k]; m.visual=TextureVisuals(material=PBRMaterial(name=k,baseColorFactor=rgba,metallicFactor=.94 if k not in ('groove','eye') else .65,roughnessFactor=rough,doubleSided=True))
 scene.add_geometry(m,node_name=k,geom_name=k)
scene.export(out+'/colgante_ramces.glb')
print('meshes',len(scene.geometry),'triangles',sum(len(m.faces) for m in scene.geometry.values()),'size',scene.extents,'bounds',scene.bounds)
# original millimetre-scale scene for local rendering if needed
