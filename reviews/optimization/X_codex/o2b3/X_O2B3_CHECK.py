from X_O2B3_REPLICATE import *
from X_O2B3_TAIL import tail
r=json.loads(Path('X_O2B3_BLIND.json').read_text())
for name,ref in [('SRC',[.19123997,.17355034,.1010054646]),('L1',[.14171257,.13715270,.0781250049])]:
 v=r[name]; c=v['coarse']
 for f in v['fock']:
  for k in ['E','S']:
   assert abs(float(tail(v[k],f['nmax']))/f['tail_'+k]-1)<1e-10
 p=v['fock'][-1]['p_H']
 coarse=project(c)[-1]['p_H']
 d=np.array([v['F'],v['Q_half'],p])-ref
 assert all(abs(d)<[1e-5,1e-5,2e-6])
 print(name,'deltas',d,'refinement',v['F']-c['F'],v['Q_half']-c['Q_half'],p-coarse,'det',v['det_E'],v['det_S'],'bounds',v['FvdG'])
print(r['reduction'],r['reduction']-(.1010054646-.0781250049),100*r['reduction']/r['SRC']['fock'][-1]['p_H'])
assert abs(r['reduction']-(.1010054646-.0781250049))<2e-6
