import numpy as np
from common import *

def slice_risk(y,p,t):
    accept=np.maximum(p,1-p)>=t
    return {'threshold':float(t),'coverage':float(accept.mean()),'accepted':int(accept.sum()),
            'risk':float(np.mean((p[accept]>=.5)!=y[accept])) if accept.any() else None}
def run():
    x,y,vx,vy,tx,ty=classification(43);w=fit(x,y);vp=probability(vx,w);tp=probability(tx,w)
    grid=np.linspace(.5,.95,10);valid=[slice_risk(vy,vp,t) for t in grid]
    eligible=[r for r in valid if r['coverage']>=.7];selected=min(eligible,key=lambda r:(r['risk'],-r['coverage']))['threshold']
    return {'validation_selected':selected,'evaluation_operating_point':slice_risk(ty,tp,selected),'evaluation_curve':[slice_risk(ty,tp,t) for t in grid],
            'checks':[check(slice_risk(ty,tp,.5)['coverage']==1,'Threshold 0.5 accepts every binary case'),check(slice_risk(np.array([0]),np.array([.5]),.9)['risk'] is None,'Empty accepted set reports undefined risk')],
            'scope':'Confidence-based abstention on synthetic classification; validation minimum coverage does not guarantee test coverage or selective risk.'}
