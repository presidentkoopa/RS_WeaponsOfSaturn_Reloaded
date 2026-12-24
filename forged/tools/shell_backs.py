"""His word, 2026-12-24 11:07: "be careful on shotgun shell textures. the back of them need to be centered".
    python shell_backs.py <gun folder> <calm.npy> <out.png> hbrass,sbrass        the back of each round, straight on, as the game mesh wears it; the cross is the true middle."""
import sys;pass
import numpy as np,cv2
J,npy,out,parts=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4].split(',')
L=np.load(J+'/low.npz');T=np.load(npy,mmap_mode='r');S=T.shape[0];im=[]
for n in parts:
    v,f,uv=L[n+'_v'],L[n+'_f'],L[n+'_uv'].reshape(-1,2)
    N=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);a=np.linalg.norm(N,axis=1);N/=np.maximum(a,1e-9)[:,None]
    # the axis of the shell: the way its length runs
    c=v.mean(0);w,V=np.linalg.eigh(np.cov((v-c).T));print(n,'verts',len(v),'uv',uv.shape,'tris',len(f))
    ax=np.array([1.,0,0]) if n[0]!='h' or 'coach' in J else np.array([.88,0,.475]);ax/=np.linalg.norm(ax)
    t=v@ax;back=t.min();u=np.cross(ax,[0,1,0]);u/=np.linalg.norm(u);y=np.cross(u,ax)
    keep=(N@ax<-.5)&(t[f].min(1)<back+.35)
    rim=v[t<back+.3];mid=(rim@y).min()/2+(rim@y).max()/2,(rim@u).min()/2+(rim@u).max()/2;R=(np.ptp(rim@y))/2*1.08
    P=420;I=np.zeros((P,P,3),np.float32);Z=np.full((P,P),1e9,np.float32)
    UV=uv.reshape(-1,3,2)
    for ti,q in zip(np.nonzero(keep)[0],f[keep]):
        p=np.c_[(v[q]@y-mid[0])/R,(v[q]@u-mid[1])/R]*P/2+P/2;w_=UV[ti]
        x0,y0=np.floor(p.min(0)).astype(int).clip(0,P-1);x1,y1=np.ceil(p.max(0)).astype(int).clip(0,P-1)
        gx,gy=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1));d=(p[1,0]-p[0,0])*(p[2,1]-p[0,1])-(p[2,0]-p[0,0])*(p[1,1]-p[0,1])
        if abs(d)<1e-6:continue
        b=((gx-p[0,0])*(p[2,1]-p[0,1])-(p[2,0]-p[0,0])*(gy-p[0,1]))/d;c_=((p[1,0]-p[0,0])*(gy-p[0,1])-(gx-p[0,0])*(p[1,1]-p[0,1]))/d;a_=1-b-c_
        m=(a_>=-.01)&(b>=-.01)&(c_>=-.01);z=a_*t[q[0]]+b*t[q[1]]+c_*t[q[2]];m&=z<Z[y0:y1+1,x0:x1+1]
        U=a_[...,None]*w_[0]+b[...,None]*w_[1]+c_[...,None]*w_[2];px=np.asarray(T[(U[...,1]*S).astype(int).clip(0,S-1),(U[...,0]*S).astype(int).clip(0,S-1)],np.float32)
        I[y0:y1+1,x0:x1+1][m]=px[m];Z[y0:y1+1,x0:x1+1][m]=z[m]
    g=(np.clip(I*1.1,0,1)**(1/2.2)*255).astype(np.uint8)[:,:,::-1].copy();cv2.line(g,(P//2-12,P//2),(P//2+12,P//2),(255,255,0),1);cv2.line(g,(P//2,P//2-12),(P//2,P//2+12),(255,255,0),1);cv2.putText(g,n,(6,20),0,.6,(255,255,255),1);im.append(g)
cv2.imwrite(out,np.hstack(im))
