import cv2,numpy as np,pickle,os
c=cv2.VideoCapture('C:/Users/user/Desktop/kkk.mp4'); G=[]
while 1:
    ok,f=c.read()
    if not ok:break
    g=cv2.cvtColor(f[362:1888],6); g=cv2.resize(g,(1080,763),interpolation=3); G.append(np.hstack([g[:,:340],g[:,-340:]]))
np.save('lados.npy',np.array(G)); G=np.array(G)
esc=[(0,140),(140,170),(177,256),(256,381),(381,530),(541,612),(612,715)]
out={}
def par(a,b,side):
    p=cv2.goodFeaturesToTrack(a,500,.005,6)
    q,s,_=cv2.calcOpticalFlowPyrLK(a,b,p,None,winSize=(25,25),maxLevel=3); r,s2,_=cv2.calcOpticalFlowPyrLK(b,a,q,None,winSize=(25,25),maxLevel=3)
    ok=(s[:,0]>0)&(s2[:,0]>0)&(np.abs(p-r).max(2)[:,0]<.5); p=p[ok,0];q=q[ok,0]
    if side: p=p+[740,0];q=q+[740,0]
    p=p*2+.5;q=q*2+.5
    if len(p)<8: return None,0,1
    M,i=cv2.estimateAffine2D(np.float32(p),np.float32(q),method=cv2.RANSAC,ransacReprojThreshold=1.2,maxIters=3000)
    return M,int(i.sum()),len(p)
for n,(a,b) in enumerate(esc):
    for side in(0,1):
        s=slice(0,340) if side==0 else slice(340,680); D=[];Q=[]
        for i in range(a,b-1):
            M,k,t=par(G[i][:,s],G[i+1][:,s],side)
            if M is None: M=(D[-1] if D else np.zeros((2,3)))+np.eye(3)[:2]
            D.append(M-np.eye(3)[:2]);Q.append(k/t)
        D=np.array(D);t=np.linspace(-1,1,len(D)); w=np.ones(len(D)); 
        med=np.array([np.median(D[max(0,i-4):i+5],0) for i in range(len(D))])
        S=np.zeros_like(D)
        for u in range(2):
            for v in range(3): S[:,u,v]=np.polyval(np.polyfit(t,med[:,u,v],5 if len(D)>60 else 3),t)
        if n>=3: S=np.array([med[max(0,i-3):i+4].mean(0) for i in range(len(med))])
        out[n,side]=(a,S)
        x0=0 if side==0 else 2160
        T=np.eye(3)
        for m in S: T=np.vstack([m+np.eye(3)[:2],[0,0,1]])@T
        print(n,side,'inl %.2f min %.2f'%(np.mean(Q),min(Q)),'borde acumulado',(T@[x0,763,1]-[x0,763,1])[:2].round(),'esq',(T@[x0,0,1]-[x0,0,1])[:2].round(),'lejos',(T@[x0-840 if side==0 else 3000,763,1]-[x0-840 if side==0 else 3000,763,1])[:2].round())
pickle.dump(out,open('mov.pkl','wb'))
